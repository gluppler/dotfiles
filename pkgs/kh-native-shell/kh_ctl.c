#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/socket.h>
#include <sys/un.h>
#include <unistd.h>

int main(int argc, char **argv) {
    const char *rt = getenv("XDG_RUNTIME_DIR");
    struct sockaddr_un addr;
    char msg[512];
    int fd, i;
    size_t pos = 0;

    if (argc < 2) {
        fprintf(stderr, "usage: kh-shell-ctl <target> [args...]\n");
        return 2;
    }
    if (!rt) rt = "/tmp";
    memset(&addr, 0, sizeof(addr));
    addr.sun_family = AF_UNIX;
    snprintf(addr.sun_path, sizeof(addr.sun_path), "%s/kh-shell.sock", rt);
    fd = socket(AF_UNIX, SOCK_STREAM, 0);
    if (fd < 0) {
        perror("socket");
        return 1;
    }
    if (connect(fd, (struct sockaddr *)&addr, sizeof(addr)) < 0) {
        perror("connect");
        close(fd);
        return 1;
    }
    for (i = 1; i < argc; i++) {
        int n = snprintf(msg + pos, sizeof(msg) - pos, "%s%s", i > 1 ? " " : "", argv[i]);
        if (n < 0 || (size_t)n >= sizeof(msg) - pos - 1) {
            fprintf(stderr, "kh-shell-ctl: command too long\n");
            close(fd);
            return 2;
        }
        pos += (size_t)n;
    }
    msg[pos++] = '\n';
    msg[pos] = '\0';
    if (write(fd, msg, pos) < 0) {
        perror("write");
        close(fd);
        return 1;
    }
    close(fd);
    return 0;
}
