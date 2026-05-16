# # See LICENSE file for full copyright and licensing details.

# {
#     'name': 'CRM Funneling Report Chart',
#     'category': 'Web',
#     'author': 'Serpent Consulting Services Pvt. Ltd.',
#     'maintainer': 'Serpent Consulting Services Pvt. Ltd.',
#     'summary': 'Funnel Chart for Leads & Opportunities',
#     'website': '',
#     'version': '12.0.1.0.1',
#     'license': 'OPL-1',
#     'depends': [
#         'crm', 'sale'
#     ],
#     'data': [
#         # "views/templates.xml",
#         "views/web_lead_funnel_chart_view.xml"
#     ],
#     'images': ['static/description/FunnelChart.png'],
#     'installable': False,
#     'auto_install': False,
# }

{
  'name': 'CRM Funneling Report Chart',
  'author': 'Arkana',
  'version': '0.1',
  'depends': [
    'crm','sale'
  ],
  'data': [
        "views/templates.xml",
        "views/web_lead_funnel_chart_view.xml"
  ],
  'qweb': [
    # 'static/src/xml/nama_widget.xml',
  ],
  'sequence': 1,
  'auto_install': False,
  'installable': True,
  'application': True,
  'category': '- Arkademy Part 1',
  'summary': 'Funnel Chart for Leads & Opportunities',
  'license': 'OPL-1',
  'website': 'https://www.arkana.co.id/',
  'description': '-',
  'images': ['static/description/FunnelChart.png'],
}
