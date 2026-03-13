frappe.ui.form.on("Voting Report", {
	refresh: function (frm) {
		if (frm.doc.question) {
			frm.add_custom_button("get polling result", function () {
				frappe.call({
					method: "vote.vote_polling.api.get_data_from_voting_report",
					args: { question: frm.doc.question },
					callback: function (r) {
						if (r.message) {
							console.log("Polling Result:", r.message);
						}
					},
				});
			});
		}
	},
});
