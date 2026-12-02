// Will one logic family drive another? A HIGH arrives safely when the driver's guaranteed VOH is at least the
// receiver's VIH, and a LOW when its VOL is at most the receiver's VIL. And the driver's highest output must not
// exceed what the receiver's inputs may take: a pin without 5 V tolerance may see only its own supply plus about
// 0.3 V. ok: works; noH or noL: that level is not guaranteed; OVER: the driver can damage the input.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module levels;
    real voh [0:6];
    real vol [0:6];
    real vih [0:6];
    real vil [0:6];
    real top [0:6];
    real limit [0:6];
    integer i, j, k, good, di, ri;

    task name(input integer n);
        case (n)
            0: $write("74LS, 5 V");
            1: $write("74HC, 5 V");
            2: $write("74HCT, 5 V");
            3: $write("74LVC, 3.3 V");
            4: $write("MCU pin, 3.3 V");
            5: $write("74LVC, 1.8 V");
            default: $write("SoC pin, 1.8 V");
        endcase
    endtask

    task set(input integer n, input real a, input real b, input real c, input real e, input real f, input real g);
        begin
            voh[n] = a; vol[n] = b; vih[n] = c; vil[n] = e; top[n] = f; limit[n] = g;
        end
    endtask

    initial begin
        set(0, 2.7, 0.5, 2.0, 0.8, 3.5, 5.5);
        set(1, 4.4, 0.33, 3.5, 1.5, 5.0, 5.5);
        set(2, 4.4, 0.33, 2.0, 0.8, 5.0, 5.5);
        set(3, 2.4, 0.4, 2.0, 0.8, 3.3, 5.5);
        set(4, 2.9, 0.4, 2.31, 0.99, 3.3, 3.6);
        set(5, 1.35, 0.45, 1.17, 0.63, 1.8, 5.5);
        set(6, 1.35, 0.45, 1.17, 0.63, 1.8, 2.1);
        $display("driver, down; receiver, across");
        $display("                     LS     HC    HCT  LVC33  MCU33  LVC18  SoC18");
        good = 0;
        for (i = 0; i < 7; i = i + 1) begin
            case (i)
                0: $write("74LS, 5 V       ");
                1: $write("74HC, 5 V       ");
                2: $write("74HCT, 5 V      ");
                3: $write("74LVC, 3.3 V    ");
                4: $write("MCU pin, 3.3 V  ");
                5: $write("74LVC, 1.8 V    ");
                default: $write("SoC pin, 1.8 V  ");
            endcase
            for (j = 0; j < 7; j = j + 1)
                if (top[i] > limit[j]) $write("   OVER");
                else if (voh[i] < vih[j]) $write("    noH");
                else if (vol[i] > vil[j]) $write("    noL");
                else begin
                    $write("     ok");
                    good = good + 1;
                end
            $display("");
        end
        $display("%0d of %0d pairs work directly", good, 7 * 7);
        for (k = 0; k < 4; k = k + 1) begin
            di = k < 2 ? 4 : k == 2 ? 3 : 6;
            ri = k == 0 ? 1 : k == 1 ? 2 : 4;
            name(di);
            $write(" into ");
            name(ri);
            $display(": high margin %.2f V, low margin %.2f V", voh[di] - vih[ri], vil[ri] - vol[di]);
        end
        $finish(0);
    end
endmodule
