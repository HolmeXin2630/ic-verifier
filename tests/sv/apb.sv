module apb;
    timeunit 1ns;
    timeprecision 1ps;

    bit clk, rst_n, psel, penable, pready;
    bit [7:0] paddr;
    int failures;
    always #5 clk = !clk;

    `define uvm_error(TAG, MSG) begin failures++; end
    `include "apb.svh"
    `undef uvm_error

    // Drive and check at falling edges, on either side of the SVA sampling edge.
    task automatic cycle(bit sel, bit en, bit ready, bit [7:0] addr,
                         int expected_failures = 0);
        int prior_failures;
        prior_failures = failures;
        psel = sel;
        penable = en;
        pready = ready;
        paddr = addr;
        @(negedge clk);
        if (failures - prior_failures != expected_failures)
            $fatal(1, "PSEL=%b PENABLE=%b PREADY=%b PADDR=%h expected %0d failures, got %0d",
                   sel, en, ready, addr, expected_failures, failures - prior_failures);
    endtask

    initial begin
        @(negedge clk);
        rst_n = 1;
        // A new SETUP may change the address after IDLE or a completed ACCESS.
        cycle(0, 0, 0, 'h00);
        cycle(1, 0, 1, 'h10);
        cycle(1, 1, 1, 'h10);
        cycle(1, 0, 0, 'h20);
        cycle(1, 1, 0, 'h20);
        cycle(1, 1, 0, 'h20);
        cycle(1, 1, 1, 'h20);

        // Reset cancels the pending check from a stalled ACCESS.
        cycle(1, 0, 1, 'h30);
        cycle(1, 1, 0, 'h30);
        rst_n = 0;
        cycle(0, 0, 0, 'h00);
        rst_n = 1;

        // These must fire, including after reset. Disabled assertions fail the test.
        cycle(1, 0, 1, 'h40);
        cycle(1, 1, 1, 'h44, 1);  // First ACCESS
        cycle(1, 0, 0, 'h50);
        cycle(1, 1, 0, 'h50);
        cycle(1, 1, 0, 'h54, 1);  // Another wait cycle
        cycle(1, 1, 1, 'h54);
        cycle(1, 0, 1, 'h60);
        cycle(1, 1, 0, 'h60);
        cycle(1, 1, 1, 'h64, 1);  // Completion after a wait
        cycle(0, 0, 0, 'h00);

        $display("PASS apb");
        $finish;
    end
endmodule
