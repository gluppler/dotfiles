// Feeding a display. A frame is width x height pixels of b bits, and redrawing it f times a second takes
// w h b f bits per second. Small displays keep their own frame memory, take SPI and are sent only what changes;
// larger ones are streamed continuously, over parallel RGB, LVDS, MIPI DSI or HDMI, with blanking time between
// lines and frames that this program takes as 25 %. MIPI DSI carries up to four lanes, each here at 1 Gb/s.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module display;
    real bits, clock, gbps;
    integer k, w, h, b, lanes;

    initial begin
        $display("  display               pixels    bits   frame KiB   SPI MHz for 30 fps   fps on 40 MHz SPI");
        for (k = 0; k < 5; k = k + 1) begin
            case (k)
                0: begin $write("  0.96 in OLED, mono     128x64"); w = 128; h = 64; b = 1; end
                1: begin $write("  1.3 in TFT, RGB565    240x240"); w = 240; h = 240; b = 16; end
                2: begin $write("  2.8 in TFT, RGB565    320x240"); w = 320; h = 240; b = 16; end
                3: begin $write("  4.3 in TFT, RGB888    480x272"); w = 480; h = 272; b = 24; end
                default: begin $write("  7 in TFT, RGB888      800x480"); w = 800; h = 480; b = 24; end
            endcase
            bits = w * h * b;
            $display("%6d%12.1f%21.1f%20.1f", b, bits / 8 / 1024, bits * 30 / 1e6, 40e6 / bits);
        end
        $display("streamed at 60 fps, RGB888, 25 %% blanking");
        $display("  resolution   pixel clock MHz    Gb/s   DSI lanes");
        for (k = 0; k < 5; k = k + 1) begin
            case (k)
                0: begin $write("  800x480     "); w = 800; h = 480; end
                1: begin $write("  1280x720    "); w = 1280; h = 720; end
                2: begin $write("  1920x1080   "); w = 1920; h = 1080; end
                3: begin $write("  2560x1440   "); w = 2560; h = 1440; end
                default: begin $write("  3840x2160   "); w = 3840; h = 2160; end
            endcase
            clock = w * h * 60 * 1.25;
            gbps = clock * 24 / 1e9;
            lanes = $rtoi($ceil(gbps));
            $write("%16.2f%8.3f%12d", clock / 1e6, gbps, lanes);
            if (lanes > 4)
                $write("   beyond four: compress or use eDP");
            $display("");
        end
        $finish(0);
    end
endmodule
