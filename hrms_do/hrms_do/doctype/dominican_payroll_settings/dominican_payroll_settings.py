# Copyright (c) 2026, Hedron SRL and contributors
# For license information, please see license.txt

import re
import frappe
from frappe.model.document import Document


class DominicanPayrollSettings(Document):
	def validate(self):
		if self.employer_rnc:
			normalized = re.sub(r"[^0-9]", "", str(self.employer_rnc))
			if len(normalized) not in (9, 11):
				frappe.throw("Employer RNC/Cédula must have 9 or 11 digits")
			self.employer_rnc = normalized
