/* A Tildagon hexpansion's EEPROM header: 32 bytes, little-endian, the last a checksum of 0x55
   and bytes 1 to 30. Built field by field, checked against the example in the documentation,
   read back, and shown catching a corrupted byte. */
#include <stdio.h>
#include <string.h>

static const unsigned char EXAMPLE[32] = {
    0x54, 0x48, 0x45, 0x58, 0x32, 0x30, 0x32, 0x34, 0x40, 0x00, 0x40, 0x00, 0x00, 0x00, 0x01, 0x00,
    0x55, 0xF0, 0x01, 0x00, 0x02, 0x00, 0x45, 0x58, 0x41, 0x4D, 0x50, 0x4C, 0x45, 0x00, 0x00, 0xEB,
};

/* `size` bytes, least significant first; returns how many were written. */
static int little(unsigned char *out, unsigned long value, int size)
{
    for (int k = 0; k < size; k++)
        out[k] = (unsigned char)(value >> (8 * k) & 255);
    return size;
}

static int checksum(const unsigned char *data)
{
    int total = 0x55;
    for (int k = 1; k < 31; k++)
        total ^= data[k];
    return total;
}

static void header(unsigned char *data, int vid, int pid, const char *name, int unique, int offset, int page,
                   unsigned long size)
{
    int n = 8;
    memcpy(data, "THEX2024", 8); /* the magic */
    n += little(data + n, (unsigned long)offset, 2);
    n += little(data + n, (unsigned long)page, 2);
    n += little(data + n, size, 4);
    n += little(data + n, (unsigned long)vid, 2);
    n += little(data + n, (unsigned long)pid, 2);
    n += little(data + n, (unsigned long)unique, 2);
    for (int k = 0; k < 9; k++) /* the name, padded with zero bytes */
        data[n++] = k < (int)strlen(name) ? (unsigned char)name[k] : 0;
    data[31] = (unsigned char)checksum(data);
}

static unsigned long field(const unsigned char *data, int at, int size)
{
    unsigned long value = 0;
    for (int k = 0; k < size; k++)
        value |= (unsigned long)data[at + k] << (8 * k);
    return value;
}

int main(void)
{
    unsigned char data[32];
    header(data, 0xF055, 0x0001, "EXAMPLE", 2, 64, 64, 0x10000);
    for (int row = 0; row < 32; row += 16)
        for (int k = 0; k < 16; k++)
            printf("%02x%c", data[row + k], k == 15 ? '\n' : ' ');
    int same = 1;
    for (int k = 0; k < 32; k++)
        same = same && data[k] == EXAMPLE[k];
    printf(same ? "the same 32 bytes as the example in the documentation\n" : "different from the documentation\n");
    char name[10];
    int length = 0;
    for (int k = 22; k < 31 && data[k] != 0; k++)
        name[length++] = (char)data[k];
    name[length] = 0;
    printf("magic %.8s: pages of %lu bytes from offset %lu, %lu bytes in all\n", (const char *)data, field(data, 10, 2),
           field(data, 8, 2), field(data, 12, 4));
    printf("vendor 0x%04lx, product 0x%04lx, unique %lu, name %s, checksum 0x%02x: %s\n", field(data, 16, 2),
           field(data, 18, 2), field(data, 20, 2), name, data[31], checksum(data) == data[31] ? "good" : "corrupt");
    data[20] ^= 1; /* one bit flipped in the unique ID */
    printf("with one bit of byte 20 flipped the checksum works out to 0x%02x against 0x%02x: %s\n", checksum(data),
           data[31], checksum(data) == data[31] ? "good" : "corrupt");
    return 0;
}
