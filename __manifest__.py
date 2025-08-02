{
    'name': 'creat_Customers',
    'version': '1.0',
    'summary': 'Deletes all customers with name "احمد" on install',
    'author': 'Ahmed bahgat',
    'depends': ['base','hr', 'hr_contract'],
    'data': [],
    'post_init_hook':'create_sample',

    'installable': True,
    'application': False,
    'auto_install':True,

}
