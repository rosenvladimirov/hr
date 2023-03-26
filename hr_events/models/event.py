# -*- coding: utf-8 -*-

from odoo import _, api, fields, models


class EventEvent(models.Model):
    """Event"""
    _inherit = 'event.event'

    course_id = fields.Many2one('hr.course', 'Course')
    course_unit_price = fields.Float('Course price', compute='_compute_course_unit_price')

    @api.multi
    def _compute_course_unit_price(self):
        for record in self:
            if len(record.event_ticket_ids.ids) > 0:
                record.course_unit_price = sum(x.price for x in record.event_ticket_ids)

    @api.one
    def button_draft(self):
        super(EventEvent, self).button_draft()
        if self.course_id:
            self.course_id.state = self.state
            self.course_id.attendant_ids.unlink()

    @api.one
    def button_confirm(self):
        super(EventEvent, self).button_confirm()

    @api.multi
    def button_cancel(self):
        super(EventEvent, self).button_cancel()
        for record in self:
            if record.course_id:
                record.course_id.state = 'cancelled'
        registration_ids = self.env['event.registration'].search([('event_id', '=', self.id),
                                                                  ('employee_id', '!=', False)])
        if self.course_id and len(registration_ids.ids) > 0:
            for line in registration_ids:
                self.course_id.attendant_ids |= line.employee_id
            self.course_id.state = 'in_progress'

    @api.one
    def button_done(self):
        super(EventEvent, self).button_done()
        registration_ids = self.env['event.registration'].search([('event_id', '=', self.id),
                                                                  ('employee_id', '!=', False)])
        if self.course_id and len(registration_ids.ids) > 0:
            for line in registration_ids:
                self.course_id.attendant_ids |= line.employee_id
            self.course_id.state = 'completed'


class EventRegistration(models.Model):
    _inherit = 'event.registration'

    employee_id = fields.Many2one('hr.employee', 'Employee')

    @api.onchange('employee_id')
    def _onchange_employee_id(self):
        for record in self:
            if record.employee_id:
                record.name = record.employee_id.name
