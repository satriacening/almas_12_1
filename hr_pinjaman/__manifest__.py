{
  'name': 'Cash Advances',
  'author': 'Saptadi Nurfarid',
  'version': '0.1',
  'depends': [
    'hr',
  ],
  'data': [
    'security/role.xml',
    'security/ir.model.access.csv',
    'views/hr_pinjaman.xml',
    'views/hr_employee.xml',
    'views/menu_item.xml',
  ],
  'qweb': [
    # 'static/src/xml/nama_widget.xml',
  ],
  'sequence': 1,
  'auto_install': False,
  'installable': True,
  'application': True,
  'category': 'Human Resources',
  'summary': 'Application Cash advance for employee',
  'license': 'OPL-1',
  'website': 'https://www.sisintegrasi.co.id/',
  'description': 'Ini adalah sebuah aplikasi untuk pemberian pinjaman kepada karywan dari perusahaan'
}