module register_file (
    input  wire        clock,
    input  wire        reset,
    input  wire [4:0]  read_address_1,
    input  wire [4:0]  read_address_2,
    output wire [31:0] read_data_1,
    output wire [31:0] read_data_2,
    input  wire        write_enable,
    input  wire [4:0]  write_address,
    input  wire [31:0] write_data
);
    reg [31:0] registers [0:31];
    integer i;

    assign read_data_1 = (read_address_1 == 0) ? 32'd0 : registers[read_address_1];
    assign read_data_2 = (read_address_2 == 0) ? 32'd0 : registers[read_address_2];

    always @(posedge clock) begin
        if (reset) begin
            for (i = 0; i < 32; i = i + 1)
                registers[i] <= 32'd0;
        end else if (write_enable && write_address != 0) begin
            registers[write_address] <= write_data;
        end
    end
endmodule

