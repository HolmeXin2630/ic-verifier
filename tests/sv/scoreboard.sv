// Isolate the documented matching logic. These stubs count UVM errors and
// invoke check_phase directly. They do not exercise UVM phasing, TLM or a DUT.
`define uvm_component_utils(TYPE)
`define uvm_error(TAG, MSG) begin errors++; $display("[%s] %s", TAG, MSG); end

class uvm_phase; endclass
class uvm_component; endclass
class uvm_scoreboard extends uvm_component;
    int errors = 0;
    function new(string name = "", uvm_component parent = null); endfunction
    virtual function void check_phase(uvm_phase phase); endfunction
endclass

class my_transaction;
    int unsigned id, payload;

    function new(int unsigned id, payload);
        this.id = id;
        this.payload = payload;
    endfunction

    function bit compare(my_transaction rhs);
        return id == rhs.id && payload == rhs.payload;
    endfunction

    function string convert2string();
        return $sformatf("payload=%0d", payload);
    endfunction
endclass

`include "scoreboard.svh"
`undef uvm_component_utils
`undef uvm_error

module scoreboard;
    ooo_scoreboard scb;
    uvm_phase phase_h;

    function automatic my_transaction item(int unsigned id, payload);
        my_transaction t = new(id, payload);
        return t;
    endfunction

    function automatic void check_result(string scenario, int mismatches, int pending);
        int reported = scb.errors;
        scb.check_phase(phase_h);
        if (reported != mismatches || scb.errors - reported != pending)
            $fatal(1, "%s: got %0d mismatches, %0d pending, expected %0d and %0d",
                   scenario, reported, scb.errors - reported, mismatches, pending);
    endfunction

    initial begin
        phase_h = new;

        // Overwriting the first expectation would make this loss invisible.
        scb = new;
        scb.write_expected(item(7, 1));
        scb.write_expected(item(7, 2));
        scb.write_actual(item(7, 2));
        check_result("lost first response", 1, 1);

        // Count every remaining transaction, even when several share an ID.
        scb = new;
        scb.write_expected(item(7, 1));
        scb.write_expected(item(7, 2));
        scb.write_actual(item(8, 1));
        scb.write_actual(item(8, 2));
        check_result("unmatched on both sides", 0, 4);

        // The actual stream completes ID 8 first. Each stream may lead.
        scb = new;
        scb.write_expected(item(7, 1));
        scb.write_expected(item(7, 2));
        scb.write_actual(item(8, 3));
        scb.write_actual(item(8, 4));
        scb.write_expected(item(8, 3));
        scb.write_actual(item(7, 1));
        scb.write_expected(item(8, 4));
        scb.write_actual(item(7, 2));
        check_result("legal interleaving", 0, 0);

        scb = new;
        scb.write_actual(item(7, 2));
        scb.write_actual(item(7, 1));
        scb.write_expected(item(7, 1));
        scb.write_expected(item(7, 2));
        check_result("reordered within one ID", 2, 0);

        scb = new;
        scb.write_expected(item(7, 1));
        scb.write_actual(item(7, 2));
        check_result("bad payload", 1, 0);

        scb = new;
        scb.write_expected(item(7, 1));
        scb.write_expected(item(8, 3));
        scb.write_actual(item(8, 3));
        check_result("loss across different IDs", 0, 1);

        $display("PASS scoreboard");
        $finish;
    end
endmodule
