`include "packaging.svh"

module packaging;
    import width_example_pkg::txn16_32_t;
    import width_example_pkg::txn32_64_t;

    initial begin
        automatic txn16_32_t narrow = new();
        automatic txn32_64_t wide = new();

        if ($bits(narrow.addr) != 16 || $bits(narrow.data) != 32)
            $fatal(1, "Expected a 16-bit address and 32-bit data");
        if ($bits(wide.addr) != 32 || $bits(wide.data) != 64)
            $fatal(1, "Expected a 32-bit address and 64-bit data");

        $display("PASS packaging");
        $finish;
    end
endmodule
