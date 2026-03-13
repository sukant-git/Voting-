frappe.ui.form.on("Create Voting", {
	onload: function (frm) {
		if (frm.is_new()) {
			frm.set_value("voter", frappe.session.user);
			frm.set_df_property("voter", "read_only", 1);
			frappe.call({
				method: "frappe.client.get_value",
				args: {
					doctype: "Question List",
					fieldname: ["question", "is_active"],
				},
				callback: function (r) {
					if (r.message && r.message.is_active) {
						let question = r.message.question;

						frm.set_value("question", question);
						frm.set_df_property("question", "read_only", 1);

						frm.trigger("question");
					} else {
						frappe.msgprint("no active question ");
					}
				},
			});
		}
	},

	question: function (frm) {
		if (frm.doc.question) {
			frappe.call({
				method: "vote.vote_polling.api.get_options_for_question",
				args: { question: frm.doc.question },
				callback: function (r) {
					if (r.message && r.message.length > 0) {
						let options = [""].concat(r.message);
						frm.set_df_property("options", "options", options);
						frm.refresh_field("options");
					} else {
						frappe.msgprint("no options found for the selected question");
					}
				},
				error: function (err) {
					console.error(err);
				},
			});
		}
	},
});
