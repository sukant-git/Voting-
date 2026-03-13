import frappe
from frappe.model.document import Document
from frappe.utils import now
from frappe.utils import now_datetime, get_datetime


class CreateVoting(Document):

    def on_submit(self):
        self.user_validate()

    def user_validate(self):
        if frappe.session.user == "Guest":
            frappe.throw("guest user not allowed")

        self.voter = frappe.session.user

        question_ls = frappe.get_single("Question List")

        if not question_ls.is_active:
            frappe.throw("voting is currently closed")

        time = frappe.get_doc("Question List")

        current_time = now_datetime()

        st_time = get_datetime(time.starting_time)

        end_time = get_datetime(time.ending_time)
        if current_time < st_time and current_time > end_time:
            frappe.throw("time limt over for this polling")

        valid_options = [opt.options for opt in question_ls.options_t]
        if self.options not in valid_options:
            frappe.throw(
                "Invalid option Please select from valid options")

        already_voted = frappe.db.exists(
            "Voting Report",
            {"voter": self.voter, "question": self.question}
        )

        if already_voted:
            frappe.throw("you have already voted for this question")

        report = frappe.get_doc({
            "doctype": "Voting Report",
            "voter": self.voter,
            "question": self.question,
            "selected_option": self.options,
            "submitted_on": now()
        })
        report.insert()
