// Five-stage RV32I course project top-level.
//
// Implement this module milestone by milestone using docs/design-contract.md.
// Keep the retirement interface stable so the CPU can be differentially
// tested against projects/rv32i-emulator.
module cpu (
    input  wire        clock,
    input  wire        reset,

    output wire [31:0] instruction_address,
    input  wire [31:0] instruction_data,

    output wire [31:0] data_address,
    output wire [31:0] data_write_data,
    output wire [3:0]  data_write_enable,
    input  wire [31:0] data_read_data,

    output wire        retire_valid,
    output wire [31:0] retire_pc,
    output wire [31:0] retire_instruction,
    output wire [4:0]  retire_rd,
    output wire [31:0] retire_rd_value
);
    // Deliberately safe starter behavior: no writes and no retirement.
    // Replace these assignments while preserving the public interface.
    assign instruction_address = 32'd0;
    assign data_address = 32'd0;
    assign data_write_data = 32'd0;
    assign data_write_enable = 4'd0;
    assign retire_valid = 1'b0;
    assign retire_pc = 32'd0;
    assign retire_instruction = instruction_data;
    assign retire_rd = 5'd0;
    assign retire_rd_value = data_read_data;
endmodule

