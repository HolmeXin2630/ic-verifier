// Minimal project-specific types for the UVC cookbook. Compile with real UVM.
interface my_if;
    logic mrst_n;
    task reset_driver_signal(); endtask
endinterface

package my_common_pkg;
    parameter int ADDR_WIDTH = 32, DATA_WIDTH = 32;
    typedef enum {APB_READ, APB_WRITE} apb_direction_e;
    typedef enum {APB_NORMAL, APB_PRIVILEGED, APB_SECURE} apb_prot_e;
endpackage

`include "my_uvc_pkg.sv"

package scoreboards_pkg;
    import uvm_pkg::*;
    class tagged_transaction extends my_uvc_pkg::my_transaction;
        int unsigned id;
    endclass
    typedef tagged_transaction my_transaction;
    `include "ordered_scoreboard.sv"
    `include "ooo_scoreboard.sv"
endpackage

module uvc;
    my_if bus();
    my_uvc_pkg::my_agent agent;
    my_uvc_pkg::my_directed_sequence directed_seq;
    my_uvc_pkg::my_random_sequence random_seq;
    my_uvc_pkg::my_error_sequence error_seq;
    scoreboards_pkg::ordered_scoreboard ordered;
    scoreboards_pkg::ooo_scoreboard by_id;
endmodule
