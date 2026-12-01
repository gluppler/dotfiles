/* Node analysis: stamp every part into G v = i, then solve by Gaussian elimination. */
#include <math.h>
#include <stdio.h>

#define MAX 4

struct part { int a, b; double value; };

/* Gaussian elimination with partial pivoting on the n by n+1 matrix m; the answer goes to x. */
static void solve(int n, double m[MAX][MAX + 1], double *x)
{
    for (int c = 0; c < n; c++) {
        int top = c;
        for (int r = c + 1; r < n; r++)
            if (fabs(m[r][c]) > fabs(m[top][c]))
                top = r;
        for (int j = 0; j <= n; j++) {
            double t = m[c][j];
            m[c][j] = m[top][j];
            m[top][j] = t;
        }
        for (int r = c + 1; r < n; r++) {
            double k = m[r][c] / m[c][c];
            for (int j = c; j <= n; j++)
                m[r][j] -= k * m[c][j];
        }
    }
    for (int r = n - 1; r >= 0; r--) {
        double s = m[r][n];
        for (int j = r + 1; j < n; j++)
            s -= m[r][j] * x[j];
        x[r] = s / m[r][r];
    }
}

/* Node voltages into v[0..nodes], v[0] being ground. Resistors are (a, b, ohms); current sources
   are (a, b, amps), taking current out of node a and pushing it into node b. */
static void nodal(int nodes, const struct part *rs, int nr, const struct part *ss, int ns, double *v)
{
    double m[MAX][MAX + 1] = {{0}};
    for (int k = 0; k < nr; k++) {
        /* Stamp: the conductance adds to both diagonal entries and subtracts from the two joining them. */
        int a = rs[k].a, b = rs[k].b;
        double cond = 1 / rs[k].value;
        if (a)
            m[a - 1][a - 1] += cond;
        if (b)
            m[b - 1][b - 1] += cond;
        if (a && b) {
            m[a - 1][b - 1] -= cond;
            m[b - 1][a - 1] -= cond;
        }
    }
    for (int k = 0; k < ns; k++) {
        if (ss[k].a)
            m[ss[k].a - 1][nodes] -= ss[k].value;
        if (ss[k].b)
            m[ss[k].b - 1][nodes] += ss[k].value;
    }
    v[0] = 0.0;
    solve(nodes, m, v + 1);
}

static void currents(const struct part *rs, int nr, const double *v)
{
    for (int k = 0; k < nr; k++)
        printf("  R%d carries %.4f mA from node %d to node %d\n", k + 1,
               (v[rs[k].a] - v[rs[k].b]) / rs[k].value * 1e3, rs[k].a, rs[k].b);
}

int main(void)
{
    /* The page's circuit: 1 mA into node 1; R1 1k from node 1 to ground, R2 1k between the nodes,
       R3 2k from node 2 to ground. */
    const struct part resistors[] = {{1, 0, 1e3}, {1, 2, 1e3}, {2, 0, 2e3}}, source[] = {{0, 1, 1e-3}};
    double v[MAX + 1];
    nodal(2, resistors, 3, source, 1, v);
    printf("v1 = %.4f V, v2 = %.4f V\n", v[1], v[2]);
    currents(resistors, 3, v);

    /* A bridge: 10 mA into node 1, five resistors among three nodes. */
    const struct part bridge[] = {{1, 2, 1e3}, {1, 3, 2e3}, {2, 3, 3e3}, {2, 0, 2e3}, {3, 0, 1e3}};
    const struct part feed[] = {{0, 1, 10e-3}};
    nodal(3, bridge, 5, feed, 1, v);
    printf("bridge: v1 = %.4f V, v2 = %.4f V, v3 = %.4f V\n", v[1], v[2], v[3]);
    currents(bridge, 5, v);
    return 0;
}
