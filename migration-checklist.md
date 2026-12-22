# HRMS Do — Dominican Republic HRMS and Payroll Migration Checklist

## Scope

Build Dominican Republic HR and payroll localization as a separate Frappe app on ERPNext 16 and HRMS 16.

- In scope: Employee, salary structures, payroll, TSS, IR-3, holidays, commissions, expenses, and statutory exports.
- Core fiscal scope: fiscal ranges, accounting mappings, DGII reports, and e-CF remain in `erpnext_do`.
- Historical HR/Odoo data migration is out of scope unless separately approved.

## App boundary

- Required apps: ERPNext, HRMS, and `erpnext_do`.
- License: GPL-3.0-only.
- Repository: `/home/ubuntu/erpnext_do/apps/hrms_do`.
- Bench: `/home/ubuntu/erpnext_do`.
- Branch: `version-16`.

## Checklist

- [x] **H0.1** Create the separate `hrms_do` app and repository.
- [x] **H0.2** Configure app dependencies and install on `do.localhost`.
  - ERPNext, HRMS, and `erpnext_do` are required dependencies.
  - Verified on `do.localhost` with all dependencies installed.
- [x] **H0.3** Inventory HRMS native salary, payroll, expense, leave, and statutory extension points.
  - Native payroll DocTypes include Salary Structure, Salary Component, Salary Structure Assignment, Payroll Entry, Salary Slip, and Additional Salary.
  - Native HR DocTypes include Employee, Leave Application, Leave Allocation, Holiday List, and Attendance/work-entry components.
  - Native expense DocTypes include Expense Claim, Expense Claim Detail, Expense Claim Type, Employee Advance, and Payment Entry/accounting integration.
  - Dominican source behavior inventory: `do_payroll` contracts, work entries, payslip inputs, salary rules, TSS, IR-3, holiday sync, and salary attachments will be mapped into `hrms_do` custom fields/DocTypes/hooks rather than copied as Odoo models.
- [ ] **H0.4** Obtain current TSS, IR-3, holiday, contribution, and payroll rules with independent specialist review.
- [x] **H1.1** Implement Dominican company/settings and RNC/TSS mappings.
  - Added company-unique `Dominican Payroll Settings` with Dominican payroll enablement, employer RNC normalization, TSS employer number, and IR-3 taxpayer number.
  - Migrated and smoke-tested normalization and invalid-length rejection. No statutory calculations are asserted.
- [ ] **H1.2** Implement salary structure and contribution components with golden-fixture tests.
- [ ] **H1.3** Implement TSS calculations and exports.
- [ ] **H1.4** Implement IR-3 calculations and exports.
- [ ] **H1.5** Implement Dominican holidays and payroll schedules.
- [ ] **H1.6** Implement commission and expense behavior where applicable.
- [ ] **H2.1** Run payroll permissions, concurrency, accounting-entry, export, install/upgrade, and multi-company tests.
- [ ] **H2.2** Obtain payroll and statutory sign-off before production release.

## Progress log

- **2026-12-22:** Created `hrms_do` as a separate GPL-v3 Frappe app for Dominican HR/payroll scope. ERP/accounting/e-CF remains in `erpnext_do`; HRMS native models remain the runtime base.
- **2026-12-22:** Inventoried HRMS 16 native salary, payroll, expense, leave, attendance, and holiday models; mapped the Dominican `do_payroll` behavior to future `hrms_do` customizations without copying Odoo implementation.
- **2026-12-22:** Resolved a scheduler startup `No module named 'hrms_do'` failure by verifying the editable package and restarting/migrating the Bench. All five apps are now active on `do.localhost`.
- **2026-12-22:** Added and migrated company-scoped `Dominican Payroll Settings`; smoke-tested RNC normalization and invalid-length rejection. No TSS/IR-3 statutory constants or formulas were implemented.
- **2026-12-22:** Added `[tool.bench.frappe-dependencies]` for Frappe, ERPNext, HRMS, and `erpnext_do`. Refreshed the editable package, built the app, and completed migration/cache verification.
