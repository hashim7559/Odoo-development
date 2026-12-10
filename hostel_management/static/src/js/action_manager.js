/** @odoo-module **/
import { registry } from "@web/core/registry";
import { BlockUI } from "@web/core/ui/block_ui";
import { download } from "@web/core/network/download";
console.log("hello world1")
console.log(registry.category("ir.actions.report handlers"))
registry.category("ir.actions.report handlers").add("xlsx", async(action)=> {
    console.log(registry.category("ir.actions.report handlers"))
    console.log("resgister.category")
    console.log(action.data)
    console.log(action.report_action)
    console.log(action.report_type)
    console.log(action.data.print_report_name)

   //Passing data to the controller to print the excel file
  if (action.report_type === 'xlsx') {
      console.log("blockui")

          BlockUI;
await download({
               url: '/xlsx_reports',
               data: action.data,
               complete: () => unblockUI,
               error: (error) => self.call('crash_manager', 'rpc_error', error),
           });console.log("after unblock")
    console.log(registry.category("ir.actions.report handlers"))

           return true
  }


});
console.log("hello world1")
