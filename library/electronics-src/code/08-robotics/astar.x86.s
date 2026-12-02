/* A* and Dijkstra's algorithm on the grid in the figure: the path, its length, and how many
   cells each expands. With h = 0, A* is Dijkstra's algorithm.
   x86-64 Linux, Intel syntax.  gcc main.s -o main -lm && ./main */
        .intel_syntax noprefix

        .equ    W, 21
        .equ    H, 13

        .section .rodata
grid:       .ascii  "....................."   # the map, W characters a row, H rows
            .ascii  "....................."
            .ascii  "......#####.........."
            .ascii  "..........#.........."
            .ascii  "..........#....#....."
            .ascii  "..........#....#....."
            .ascii  "S.........#....#....G"
            .ascii  "..........#....#....."
            .ascii  "..........#....#....."
            .ascii  "..........#.........."
            .ascii  "......#####.........."
            .ascii  "....................."
            .ascii  "....................."
        .align 4
steps_x:    .long   1, -1, 0, 0         # the four neighbours: right, left, down, up
steps_y:    .long   0, 0, 1, -1
fmt_dijk:   .asciz  "Dijkstra (h = 0): path of %d steps, %d cells expanded\n"
fmt_astar:  .asciz  "A* (Manhattan):   path of %d steps, %d cells expanded\n"
fmt_rows:   .asciz  "%s   %s\n"

        .bss
        .align 8
frontier:   .zero   16 * 4 * W * H      # (f, h, x, y) entries waiting to be expanded
waiting:    .zero   4                   # how many
use_h:      .zero   4                   # 1 for A*, 0 for Dijkstra
start_x:    .zero   4
start_y:    .zero   4
goal_x:     .zero   4
goal_y:     .zero   4
cost:       .zero   4 * W * H           # steps from the start, per cell
came:       .zero   8 * W * H           # the cell each was reached from, (x, y)
closed:     .zero   4 * W * H           # 1 once expanded
left:       .zero   (W + 1) * H         # the two pictures, one text row per grid row
right:      .zero   (W + 1) * H

        .text
# find: a character in edi.  Returns the x of its last place in the map in eax and its y in edx.
find:
        lea     r8, [rip + grid]
        xor     ecx, ecx
        xor     r9d, r9d
1:      cmp     byte ptr [r8 + rcx], dil
        cmove   r9d, ecx
        inc     ecx
        cmp     ecx, W * H
        jne     1b
        mov     eax, r9d
        xor     edx, edx
        mov     ecx, W
        div     ecx                     # eax: the row, edx: the column
        mov     ecx, eax
        mov     eax, edx
        mov     edx, ecx
        ret

# heur: x in edi, y in esi.  h: the Manhattan distance to the goal, or 0 for Dijkstra.
# Changes only eax, r10 and r11.
heur:
        xor     eax, eax
        cmp     dword ptr [rip + use_h], 0
        je      1f
        mov     eax, edi
        sub     eax, [rip + goal_x]
        mov     r10d, eax
        neg     r10d
        cmovns  eax, r10d               # |x - goal x|
        mov     r11d, esi
        sub     r11d, [rip + goal_y]
        mov     r10d, r11d
        neg     r10d
        cmovns  r11d, r10d              # |y - goal y|
        add     eax, r11d
1:      ret

# fpush: f in edi, h in esi, x in edx, y in ecx.  Adds an entry to the frontier.
# Changes only rax and r10.
fpush:
        mov     eax, [rip + waiting]
        shl     eax, 4
        lea     r10, [rip + frontier]
        add     r10, rax
        mov     [r10], edi
        mov     [r10 + 4], esi
        mov     [r10 + 8], edx
        mov     [r10 + 12], ecx
        inc     dword ptr [rip + waiting]
        ret

# fpop: takes the entry with the smallest (f, h, x, y), searching the whole frontier: small
# enough here.  Returns its x in eax and its y in edx.
fpop:
        lea     r8, [rip + frontier]
        mov     r9d, [rip + waiting]
        xor     esi, esi                # the best so far
        mov     edi, 1                  # k
1:      cmp     edi, r9d
        jge     4f
        mov     eax, edi
        shl     eax, 4
        lea     r10, [r8 + rax]         # entry k
        mov     eax, esi
        shl     eax, 4
        lea     r11, [r8 + rax]         # the best
        xor     ecx, ecx
2:      mov     eax, [r10 + rcx*4]
        cmp     eax, [r11 + rcx*4]
        jne     3f                      # the first field that differs decides
        inc     ecx
        cmp     ecx, 4
        jne     2b
        jmp     5f
3:      jge     5f
        mov     esi, edi
5:      inc     edi
        jmp     1b
4:      mov     eax, esi
        shl     eax, 4
        lea     r10, [r8 + rax]
        mov     edi, [r10 + 8]
        mov     esi, [r10 + 12]
        lea     eax, [r9 - 1]
        shl     eax, 4
        mov     rcx, [r8 + rax]         # the last entry fills the gap
        mov     [r10], rcx
        mov     rcx, [r8 + rax + 8]
        mov     [r10 + 8], rcx
        dec     dword ptr [rip + waiting]
        mov     eax, edi
        mov     edx, esi
        ret

# search: use_h in edi, the picture at rsi (+ expanded, * on the path).
# Returns the path length in eax and how many cells it expanded in edx.
search:
        push    rbp
        push    rbx
        push    r12
        push    r13
        push    r14
        push    r15
        sub     rsp, 8
        mov     [rip + use_h], edi
        mov     r15, rsi                # the picture
        mov     edi, 'S'
        call    find
        mov     [rip + start_x], eax
        mov     [rip + start_y], edx
        mov     edi, 'G'
        call    find
        mov     [rip + goal_x], eax
        mov     [rip + goal_y], edx
        lea     rax, [rip + cost]
        lea     rcx, [rip + closed]
        xor     edx, edx
1:      mov     dword ptr [rax + rdx*4], 1000000
        mov     dword ptr [rcx + rdx*4], 0
        inc     edx
        cmp     edx, W * H
        jne     1b
        imul    edx, [rip + start_y], W
        add     edx, [rip + start_x]
        mov     dword ptr [rax + rdx*4], 0
        mov     dword ptr [rip + waiting], 0
        mov     edi, [rip + start_x]
        mov     esi, [rip + start_y]
        call    heur
        mov     edi, eax
        mov     esi, eax
        mov     edx, [rip + start_x]
        mov     ecx, [rip + start_y]
        call    fpush                   # the lowest f first, then the lowest h
        xor     r14d, r14d              # cells expanded
.Lsearch:
        cmp     dword ptr [rip + waiting], 0
        je      .Ldone
        call    fpop
        mov     r12d, eax               # x
        mov     r13d, edx               # y
        imul    ebx, r13d, W
        add     ebx, r12d               # the cell's index
        lea     rax, [rip + closed]
        cmp     dword ptr [rax + rbx*4], 0
        jne     .Lsearch                # already expanded by a cheaper route
        mov     dword ptr [rax + rbx*4], 1
        inc     r14d
        cmp     r12d, [rip + goal_x]
        jne     2f
        cmp     r13d, [rip + goal_y]
        je      .Ldone
2:      xor     ebp, ebp                # k: each neighbour
3:      lea     rax, [rip + steps_x]
        mov     edx, [rax + rbp*4]
        add     edx, r12d               # nx
        lea     rax, [rip + steps_y]
        mov     ecx, [rax + rbp*4]
        add     ecx, r13d               # ny
        cmp     edx, 0
        jl      4f
        cmp     edx, W
        jge     4f
        cmp     ecx, 0
        jl      4f
        cmp     ecx, H
        jge     4f
        imul    r8d, ecx, W
        add     r8d, edx                # the neighbour's index
        lea     rax, [rip + grid]
        cmp     byte ptr [rax + r8], 35 # '#', a wall
        je      4f
        lea     rax, [rip + cost]
        mov     r9d, [rax + rbx*4]
        inc     r9d                     # a step further than this cell
        cmp     r9d, [rax + r8*4]
        jge     4f
        mov     [rax + r8*4], r9d
        lea     rax, [rip + came]
        mov     [rax + r8*8], r12d
        mov     [rax + r8*8 + 4], r13d
        mov     edi, edx
        mov     esi, ecx
        call    heur
        lea     edi, [r9 + rax]         # f = cost + h
        mov     esi, eax
        call    fpush
4:      inc     ebp
        cmp     ebp, 4
        jne     3b
        jmp     .Lsearch

.Ldone:
        lea     r8, [rip + closed]
        lea     r9, [rip + grid]
        xor     ecx, ecx                # y
5:      xor     edx, edx                # x
6:      imul    eax, ecx, W
        add     eax, edx
        movzx   r10d, byte ptr [r9 + rax]
        mov     r11d, '+'
        cmp     dword ptr [r8 + rax*4], 0
        cmovne  r10d, r11d
        imul    eax, ecx, W + 1
        add     eax, edx
        mov     [r15 + rax], r10b
        inc     edx
        cmp     edx, W
        jne     6b
        imul    eax, ecx, W + 1
        mov     byte ptr [r15 + rax + W], 0
        inc     ecx
        cmp     ecx, H
        jne     5b
        lea     r8, [rip + came]        # the path, back from the goal
        imul    eax, [rip + goal_y], W
        add     eax, [rip + goal_x]
        mov     ecx, [r8 + rax*8]
        mov     edx, [r8 + rax*8 + 4]
7:      cmp     ecx, [rip + start_x]
        jne     8f
        cmp     edx, [rip + start_y]
        je      9f
8:      imul    eax, edx, W + 1
        add     eax, ecx
        mov     byte ptr [r15 + rax], '*'
        imul    eax, edx, W
        add     eax, ecx
        mov     ecx, [r8 + rax*8]
        mov     edx, [r8 + rax*8 + 4]
        jmp     7b
9:      imul    eax, [rip + start_y], W + 1
        add     eax, [rip + start_x]
        mov     byte ptr [r15 + rax], 'S'
        imul    eax, [rip + goal_y], W + 1
        add     eax, [rip + goal_x]
        mov     byte ptr [r15 + rax], 'G'
        imul    eax, [rip + goal_y], W
        add     eax, [rip + goal_x]
        lea     rcx, [rip + cost]
        mov     eax, [rcx + rax*4]      # the path's length
        mov     edx, r14d
        add     rsp, 8
        pop     r15
        pop     r14
        pop     r13
        pop     r12
        pop     rbx
        pop     rbp
        ret

        .globl  main
main:
        push    rbp
        mov     rbp, rsp
        push    rbx
        push    r12

        xor     edi, edi
        lea     rsi, [rip + left]
        call    search
        mov     esi, eax
        lea     rdi, [rip + fmt_dijk]
        xor     eax, eax
        call    printf@PLT
        mov     edi, 1
        lea     rsi, [rip + right]
        call    search
        mov     esi, eax
        lea     rdi, [rip + fmt_astar]
        xor     eax, eax
        call    printf@PLT
        xor     ebx, ebx
.Lrow:
        imul    eax, ebx, W + 1
        lea     rsi, [rip + left]
        add     rsi, rax
        lea     rdx, [rip + right]
        add     rdx, rax
        lea     rdi, [rip + fmt_rows]
        xor     eax, eax
        call    printf@PLT
        inc     ebx
        cmp     ebx, H
        jne     .Lrow

        xor     eax, eax
        pop     r12
        pop     rbx
        pop     rbp
        ret

        .section .note.GNU-stack,"",@progbits
