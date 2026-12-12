`timescale 1ns/1ps

module tb_mac;
    localparam int N = 200;

    logic clk = 0;
    logic rst, first, valid;
    logic signed [15:0] a, b;
    logic signed [31:0] acc;

    mac #(.ACC_W(32)) dut (
        .clk(clk), .rst(rst), .first(first), .valid(valid),
        .a(a), .b(b), .acc(acc)
    );

    always #5 clk = ~clk;

    logic signed [15:0] taps [0:60];
    logic signed [15:0] xin  [0:1999];
    logic signed [15:0] yexp [0:1999];

    logic signed [31:0] shifted;
    logic signed [15:0] y;
    int errors;

    initial begin
        $dumpfile("sim/mac.vcd");
        $dumpvars(0, tb_mac);

        $readmemh("vectors/impulse_in.hex", xin);
        $readmemh("vectors/impulse_out.hex", yexp);

        errors = 0;
        rst = 1; first = 0; valid = 0; a = 0; b = 0;
        repeat (2) @(posedge clk);
        rst = 0;

        for (int n = 0; n < N; n++) begin
            for (int k = 0; k < 61; k++) begin
                @(negedge clk);
                valid = 1;
                first = (k == 0);
                b     = taps[k];
                if (n - k >= 0) a = xin[n - k];
                else            a = 0;
            end
            @(negedge clk);
            valid = 0;

            shifted = (acc + (1 <<< 14)) >>> 15;
            if (shifted > 32767)       y = 32767;
            else if (shifted < -32768) y = -32768;
            else                       y = shifted[15:0];

            if (y !== yexp[n]) begin
                errors++;
                if (errors <= 5)
                    $display("MISMATCH n=%0d: got %0d expected %0d", n, y, yexp[n]);
            end
        end

        if (errors == 0) $display("PASS: all %0d samples match", N);
        else             $display("FAIL: %0d mismatches", errors);
        $finish;
    end
endmodule