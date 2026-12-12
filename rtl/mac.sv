module mac #(
    parameter int ACC_W = ____
) (
    input  logic        clk,
    input  logic        rst,
    input  logic        first,
    input  logic        valid,
    input  logic signed [15:0]  a,
    input  logic signed [15:0]  b,
    output logic signed [ACC_W-1:0] acc
);

    logic signed [31:0] prod;
    assign prod = a * b;

    always_ff @(posedge clk) begin
        if (rst)
            acc <= 0;
        else if (valid) begin
            if (first)
                acc <= prod;
            else
                acc <= acc + prod;
        end
    end

endmodule

