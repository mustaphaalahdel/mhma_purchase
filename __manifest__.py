{
    'name': 'MHMA Purchase',
    'version': '17.0.1.0.0',
    'category': 'Purchases',
    'summary': """Helps to configure the product in purchase order line""",
    'description': """The module helps you to override purchase_order_line to add 
     the product configurate in  an RFQ """,
    'author': 'Cybrosys Techno Solutions',
    'company': 'Cybrosys Techno Solutions',
    'maintainer': 'Cybrosys Techno Solutions',
    'website': 'https://www.cybrosys.com',
    'images': ['static/description/banner.jpg'],
    'license': 'AGPL-3',
    'depends': ['purchase_product_matrix'],
    'data': [
        'views/optional_product_template.xml',
        'views/purchase_order_views.xml',
        'views/product_template_views.xml',
        'views/purchase_order_line_detail.xml',
        'views/mail_message.xml',
        'views/menu.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'mhma_purchase/static/src/js/purchase_product_field.js',
            'mhma_purchase/static/src/js/product_configurator_dialog/product_configurator_dialog.js',
            'mhma_purchase/static/src/js/product_configurator_dialog/product_configurator_dialog.xml',
            'mhma_purchase/static/src/js/product_list/product_list.js',
            'mhma_purchase/static/src/js/product_list/product_list.xml',
            'mhma_purchase/static/src/js/product/product.js',
            'mhma_purchase/static/src/js/product/product_template.xml',
            'mhma_purchase/static/src/js/product_template_attribute_line/product_template_attribute_line.js',
            'mhma_purchase/static/src/js/product_template_attribute_line/product_template_attribute_line.xml',
            'mhma_purchase/static/src/js/product/product.scss',
            'mhma_purchase/static/src/js/product_template_attribute_line/product_template_attribute_line.scss'
        ],
    },
    'installable': True,
    'auto_install': False,
    'application': False
}
