from . import models

def create_sample(env):
    # إنشاء الموظف وتخزينه في متغير
    employee = env['hr.employee'].create({
        'name': 'ahmedbahgat',
    })

    # إنشاء العقد وربطه بالموظف
    env['hr.contract'].create({
        'name': 'ahmed',
        'employee_id': employee.id,
        'wage': 5000,
        'date_start': '2025-08-01',
        'state': 'open',  # ممكن تخليها draft لو حابب تبدأ بحالة مختلفة
    })





