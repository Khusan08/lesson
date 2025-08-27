# -*- coding: utf-8 -*-
# from odoo import http


# class Lesson(http.Controller):
#     @http.route('/lesson/lesson', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/lesson/lesson/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('lesson.listing', {
#             'root': '/lesson/lesson',
#             'objects': http.request.env['lesson.lesson'].search([]),
#         })

#     @http.route('/lesson/lesson/objects/<model("lesson.lesson"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('lesson.object', {
#             'object': obj
#         })

