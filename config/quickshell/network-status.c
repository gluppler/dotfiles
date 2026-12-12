#define _DEFAULT_SOURCE
#include <errno.h>
#include <linux/rtnetlink.h>
#include <net/if.h>
#include <poll.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <sys/ioctl.h>
#include <sys/socket.h>
#include <unistd.h>

enum connection { DISCONNECTED, CONNECTED, WIRELESS };

struct route {
    unsigned int interface;
    uint32_t metric;
    bool forwards;
    bool indirect;
};

struct default_link {
    enum connection status;
    char interface[IF_NAMESIZE];
};

struct best_route {
    uint32_t metric;
    bool found;
    struct default_link link;
};

static bool read_default(const struct nlmsghdr *message, struct route *result)
{
    if ((message->nlmsg_type != RTM_NEWROUTE && message->nlmsg_type != RTM_DELROUTE)
        || message->nlmsg_len < NLMSG_LENGTH(sizeof(struct rtmsg)))
        return false;

    const struct rtmsg *route = NLMSG_DATA(message);
    if ((route->rtm_family != AF_INET && route->rtm_family != AF_INET6)
        || route->rtm_dst_len || route->rtm_src_len || route->rtm_tos
        || (route->rtm_flags & RTM_F_CLONED))
        return false;

    unsigned int table = route->rtm_table;
    *result = (struct route) { .forwards = route->rtm_type == RTN_UNICAST };
    unsigned int remaining = RTM_PAYLOAD(message);
    for (const struct rtattr *attr = RTM_RTA(route); RTA_OK(attr, remaining);
         attr = RTA_NEXT(attr, remaining)) {
        if (RTA_PAYLOAD(attr) < sizeof(uint32_t))
            continue;
        uint32_t value;
        memcpy(&value, RTA_DATA(attr), sizeof(value));
        switch (attr->rta_type) {
            case RTA_TABLE: table = value; break;
            case RTA_PRIORITY: result->metric = value; break;
            case RTA_OIF: result->interface = value; break;
            case RTA_NH_ID:
            case RTA_MULTIPATH: result->indirect = true; break;
        }
    }
    return table == RT_TABLE_MAIN;
}

static struct default_link classify(int links, const struct route *route)
{
    struct ifreq link = {0};
    if (!route->forwards || !route->interface
        || !if_indextoname(route->interface, link.ifr_name)
        || ioctl(links, SIOCGIFFLAGS, &link) < 0
        || !(link.ifr_flags & IFF_UP) || (link.ifr_flags & IFF_LOOPBACK))
        return (struct default_link) {0};

    char wireless[sizeof("/sys/class/net//phy80211") + IF_NAMESIZE];
    snprintf(wireless, sizeof(wireless), "/sys/class/net/%s/phy80211", link.ifr_name);
    struct default_link result = { .status = access(wireless, F_OK) == 0 ? WIRELESS : CONNECTED };
    memcpy(result.interface, link.ifr_name, sizeof(result.interface));
    return result;
}

static int routing_socket(unsigned int groups)
{
    const int fd = socket(AF_NETLINK, SOCK_RAW | SOCK_CLOEXEC, NETLINK_ROUTE);
    if (fd < 0)
        return -1;
    struct sockaddr_nl address = { .nl_family = AF_NETLINK, .nl_groups = groups };
    if (bind(fd, (const struct sockaddr *) &address, sizeof(address)) == 0)
        return fd;
    close(fd);
    return -1;
}

static ssize_t receive(int fd, void *buffer, size_t capacity)
{
    struct sockaddr_nl sender = {0};
    socklen_t sender_size = sizeof(sender);
    ssize_t size = recvfrom(fd, buffer, capacity, MSG_TRUNC, (struct sockaddr *) &sender, &sender_size);
    if (sender.nl_pid)
        return 0;
    return size;
}

static int route_snapshot(int fd, int links, struct default_link *result)
{
    const struct {
        struct nlmsghdr header;
        struct rtmsg route;
    } request = {
        .header = {
            .nlmsg_len = NLMSG_LENGTH(sizeof(struct rtmsg)),
            .nlmsg_type = RTM_GETROUTE,
            .nlmsg_flags = NLM_F_REQUEST | NLM_F_DUMP,
            .nlmsg_seq = 1,
        },
        .route = { .rtm_family = AF_UNSPEC },
    };
    const struct sockaddr_nl kernel = { .nl_family = AF_NETLINK };
    if (sendto(fd, &request, request.header.nlmsg_len, 0,
               (const struct sockaddr *) &kernel, sizeof(kernel)) < 0)
        return -1;

    struct best_route best[2] = {0};
    _Alignas(struct nlmsghdr) unsigned char buffer[32768];
    for (;;) {
        const ssize_t size = receive(fd, buffer, sizeof(buffer));
        if (size < 0)
            return errno == EINTR || errno == ENOBUFS ? -EAGAIN : -1;
        if ((size_t) size > sizeof(buffer))
            return -1;
        unsigned int remaining = (unsigned int) size;
        for (const struct nlmsghdr *message = (const struct nlmsghdr *) buffer;
             NLMSG_OK(message, remaining); message = NLMSG_NEXT(message, remaining)) {
            if (message->nlmsg_seq != request.header.nlmsg_seq)
                continue;
            if (message->nlmsg_flags & NLM_F_DUMP_INTR)
                return -EAGAIN;
            if (message->nlmsg_type == NLMSG_ERROR)
                return -1;
            if (message->nlmsg_type == NLMSG_DONE) {
                int error = 0;
                if (message->nlmsg_len >= NLMSG_LENGTH(sizeof(error)))
                    memcpy(&error, NLMSG_DATA(message), sizeof(error));
                if (error)
                    return -1;
                *result = best[0].link.status != DISCONNECTED ? best[0].link : best[1].link;
                return 0;
            }

            struct route route;
            if (!read_default(message, &route) || route.indirect)
                continue;
            const struct rtmsg *entry = NLMSG_DATA(message);
            if (entry->rtm_flags & (RTNH_F_LINKDOWN | RTNH_F_DEAD))
                continue;
            struct best_route *family = &best[entry->rtm_family == AF_INET6];
            if (!family->found || route.metric < family->metric) {
                family->found = true;
                family->metric = route.metric;
                family->link = classify(links, &route);
            }
        }
    }
}

static int refresh(int links, struct default_link *result)
{
    int status;
    do {
        const int fd = routing_socket(0);
        if (fd < 0)
            return -1;
        status = route_snapshot(fd, links, result);
        close(fd);
    } while (status == -EAGAIN);
    return status;
}

static int route_changed(int fd)
{
    _Alignas(struct nlmsghdr) unsigned char buffer[32768];
    const ssize_t size = receive(fd, buffer, sizeof(buffer));
    if (size < 0)
        return errno == ENOBUFS ? 1 : errno == EINTR ? 0 : -1;
    if ((size_t) size > sizeof(buffer))
        return 1;
    unsigned int remaining = (unsigned int) size;
    for (const struct nlmsghdr *message = (const struct nlmsghdr *) buffer;
         NLMSG_OK(message, remaining); message = NLMSG_NEXT(message, remaining)) {
        struct route route;
        if (message->nlmsg_type == RTM_NEWLINK || message->nlmsg_type == RTM_DELLINK
            || read_default(message, &route))
            return 1;
    }
    return 0;
}

int main(void)
{
    const int events = routing_socket(RTMGRP_LINK | RTMGRP_IPV4_ROUTE | RTMGRP_IPV6_ROUTE);
    const int links = socket(AF_INET, SOCK_DGRAM | SOCK_CLOEXEC, 0);
    if (events < 0 || links < 0)
        return 1;

    struct pollfd fds[] = {
        { .fd = events, .events = POLLIN },
        { .fd = STDIN_FILENO, .events = POLLIN },
    };
    static const char *const states[] = { "disconnected", "connected", "wireless" };
    struct default_link previous = {0};
    bool published = false;
    int changed = 1;
    for (;;) {
        if (changed) {
            struct default_link current;
            if (refresh(links, &current) < 0)
                return 1;
            if (!published || current.status != previous.status || strcmp(current.interface, previous.interface)) {
                if (printf("%s\t%s\n", states[current.status], current.interface) < 0 || fflush(stdout) != 0)
                    return 1;
                previous = current;
                published = true;
            }
        }
        if (poll(fds, 2, -1) < 0) {
            if (errno != EINTR)
                return 1;
            changed = 0;
            continue;
        }
        changed = 0;
        if (fds[0].revents) {
            changed = route_changed(events);
            if (changed < 0)
                return 1;
        }
        if (fds[1].revents) {
            char request[64];
            if (read(STDIN_FILENO, request, sizeof(request)) <= 0)
                return 0;
            changed = 1;
        }
    }
}
