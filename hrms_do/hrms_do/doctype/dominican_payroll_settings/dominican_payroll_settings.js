frappe.ui.form.on("Dominican Payroll Settings", {
	refresh(frm) {
		if (!frm.doc.enable_dominican_payroll) {
			frm.dashboard.add_comment(__("Dominican payroll localization is disabled."), "orange", true);
		}
	},
});
