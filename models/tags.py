from odoo import api, fields, models



class HospitalTags(models.Model):
    _name = "hospital.tags"
    _description = "This model is for tag"

    name = fields.Char(string='Name', required=True, trim=False)
    color = fields.Integer(string='Color')


    @api.returns('self', lambda value: value.id)
    def copy(self, default=None):
        if default is None:
            default = {}
        if not default.get('name'):
            default['name'] = self.name + " (duplicate)"
        return super(HospitalTags, self).copy(default)


    _sql_constraints = [
        ('unique_tag_name', 'unique (name)', "Tag name already exists !"),
    ]

    def add_new_tag(self):
       self.env['hospital.tags'].create({
           'name': 'abdi'
       })

    def browse_tag(self):
        tag = self.env['hospital.tags'].browse(12)
        if tag.exists():
            print("tag name", tag.name)

    def write_tag(self):
        tag = self.env['hospital.tags'].browse(12)
        if tag.exists():
            tag.write({
                'name':'Student'
            })

    def unlink_tag(self):
        tag = self.env['hospital.tags'].browse(28)
        if tag.exists():
          tag.unlink()
          print("Tag Deleted")


    def search_tag(self):
        tag = self.env['hospital.tags'].search([])
        print(tag)

    def search_count_tag(self):
        tag = self.env['hospital.tags'].search_count([
            ('name','=','Vip')
        ])
        print(tag)

    def get_metadata_tag(self):
        tag = self.env['hospital.tags'].browse(14).get_metadata()
        print(tag)













