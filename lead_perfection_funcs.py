"""مولّد تلقائياً — مكتبة lead_perfection لـ APL.

مكتبة lead_perfection للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lead_perfection، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LEAD_PERFECTION_FUNCS = {
    "ليد_بيرفيكتيون_دونلودس_دونلودس": "lead_perfection.downloads.Downloads",
    "ليد_بيرفيكتيون_دونلودس_دونلودس_بروسيس_استدعاء_هيستوري_كسمل": "lead_perfection.downloads.Downloads.process_call_history_xml",
    "ليد_بيرفيكتيون_دونلودس_دونلودس_بروسيس_نوتيس_كسمل": "lead_perfection.downloads.Downloads.process_notes_xml",
    "ليد_بيرفيكتيون_دونلودس_دونلودس_جلب_ليدس_حسب_كقديد": "lead_perfection.downloads.Downloads.get_leads_by_cqdid",
    "ليد_بيرفيكتيون_دونلودس_دونلودس_جلب_ليدس_حسب_كقديد_لونج": "lead_perfection.downloads.Downloads.get_leads_by_cqdid_long",
    "ليد_بيرفيكتيون_ساليس_ساليس": "lead_perfection.sales.Sales",
    "ليد_بيرفيكتيون_ساليس_ساليس_أضف_جوب_يماجيس": "lead_perfection.sales.Sales.add_job_images",
    "ليد_بيرفيكتيون_ساليس_ساليس_أضف_ساليس_جوب_بيمينت": "lead_perfection.sales.Sales.add_sales_job_payment",
    "ليد_بيرفيكتيون_ساليس_ساليس_أضف_ساليس_جوب_كوست": "lead_perfection.sales.Sales.add_sales_job_cost",
    "ليد_بيرفيكتيون_ساليس_ساليس_أضف_ساليس_جوب_كوميسيون": "lead_perfection.sales.Sales.add_sales_job_commission",
    "ليد_بيرفيكتيون_ساليس_ساليس_أضف_ساليسمان_يماجيس": "lead_perfection.sales.Sales.add_salesman_images",
    "ليد_بيرفيكتيون_ساليس_ساليس_أضف_نوتيس": "lead_perfection.sales.Sales.add_notes",
    "ليد_بيرفيكتيون_ساليس_ساليس_جلب_بروسبيكت_جوب_يد": "lead_perfection.sales.Sales.get_prospect_job_id",
    "ليد_بيرفيكتيون_ساليس_ساليس_جلب_ساليس_إحصاءات": "lead_perfection.sales.Sales.get_sales_stats",
    "ليد_بيرفيكتيون_ساليس_ساليس_جلب_ساليس_ابت_ديتيل": "lead_perfection.sales.Sales.get_sales_appt_detail",
    "ليد_بيرفيكتيون_ساليس_ساليس_جلب_ساليس_ابت_ديتيل_تاريخ_مدى": "lead_perfection.sales.Sales.get_sales_appt_detail_date_range",
    "ليد_بيرفيكتيون_ساليس_ساليس_جلب_ساليس_ابت_ديسب_برود": "lead_perfection.sales.Sales.get_sales_appt_disp_prod",
    "ليد_بيرفيكتيون_ساليس_ساليس_جلب_ساليس_ابت_قائمة": "lead_perfection.sales.Sales.get_sales_appt_list",
    "ليد_بيرفيكتيون_ساليس_ساليس_جلب_ساليس_ابت_كال": "lead_perfection.sales.Sales.get_sales_appt_cal",
    "ليد_بيرفيكتيون_ساليس_ساليس_جلب_ساليس_ابت_يوم_قائمة": "lead_perfection.sales.Sales.get_sales_appt_day_list",
    "ليد_بيرفيكتيون_ساليس_ساليس_جلب_ساليس_افتح": "lead_perfection.sales.Sales.get_sales_open",
    "ليد_بيرفيكتيون_ساليس_ساليس_جلب_ساليس_جوب_ديتيل": "lead_perfection.sales.Sales.get_sales_job_detail",
    "ليد_بيرفيكتيون_ساليس_ساليس_جلب_ساليس_ستشيد_ديتيل": "lead_perfection.sales.Sales.get_sales_sched_detail",
    "ليد_بيرفيكتيون_ساليس_ساليس_جلب_ساليس_ستشيد_كال": "lead_perfection.sales.Sales.get_sales_sched_cal",
    "ليد_بيرفيكتيون_ساليس_ساليس_جلب_لينكس": "lead_perfection.sales.Sales.get_links",
    "ليد_بيرفيكتيون_ساليس_ساليس_حدّث_ساليس_ابت_ديتيل": "lead_perfection.sales.Sales.update_sales_appt_detail",
    "ليد_بيرفيكتيون_ساليس_ساليس_حدّث_ساليس_ابت_ديتيل_2": "lead_perfection.sales.Sales.update_sales_appt_detail2",
    "ليد_بيرفيكتيون_ساليس_ساليس_حدّث_ساليس_ابت_ديتيل_3": "lead_perfection.sales.Sales.update_sales_appt_detail3",
    "ليد_بيرفيكتيون_ساليس_ساليس_حدّث_ساليس_اك": "lead_perfection.sales.Sales.update_sales_ack",
    "ليد_بيرفيكتيون_ساليس_ساليس_حدّث_ساليس_جوب_ديتيل": "lead_perfection.sales.Sales.update_sales_job_detail",
    "ليد_بيرفيكتيون_ساليس_ساليس_حدّث_ساليس_جوب_كوست": "lead_perfection.sales.Sales.update_sales_job_cost",
    "ليد_بيرفيكتيون_ساليس_ساليس_حدّث_ساليس_ستشيد_ديتيل": "lead_perfection.sales.Sales.update_sales_sched_detail",
    "ليد_بيرفيكتيون_ساليس_ساليس_ساليس_لوجين_ميساج": "lead_perfection.sales.Sales.sales_login_message",
    "ليد_بيرفيكتيون_كانفاس_كانفاس": "lead_perfection.canvass.Canvass",
    "ليد_بيرفيكتيون_كانفاس_كانفاس_أضف_كانفاس_بوفلوتس": "lead_perfection.canvass.Canvass.add_canvass_pofloats",
    "ليد_بيرفيكتيون_كانفاس_كانفاس_أضف_كانفاس_بوفلوتس_2": "lead_perfection.canvass.Canvass.add_canvass_pofloats2",
    "ليد_بيرفيكتيون_كانفاس_كانفاس_أضف_كانفاس_يماجيس": "lead_perfection.canvass.Canvass.add_canvass_images",
    "ليد_بيرفيكتيون_كانفاس_كانفاس_جلب_كانفاس_برود": "lead_perfection.canvass.Canvass.get_canvass_prod",
    "ليد_بيرفيكتيون_كانفاس_كانفاس_جلب_كانفاسيد_ريجيون": "lead_perfection.canvass.Canvass.get_canvassed_region",
    "ليد_بيرفيكتيون_كانفاس_كانفاس_جلب_كانفاسيد_معلومات": "lead_perfection.canvass.Canvass.get_canvassed_info",
    "ليد_بيرفيكتيون_كانفاس_كانفاس_كانفاس_فاليدات_لوجين": "lead_perfection.canvass.Canvass.canvass_validate_login",
    "ليد_بيرفيكتيون_كلينت_اوثينتيكاتيون_خطأ": "lead_perfection.client.AuthenticationError",
    "ليد_بيرفيكتيون_كلينت_كلينت": "lead_perfection.client.Client",
    "ليد_بيرفيكتيون_كلينت_كلينت_اوثينتيكات": "lead_perfection.client.Client.authenticate",
    "ليد_بيرفيكتيون_كلينت_كلينت_جلب_كريدينتيالس": "lead_perfection.client.Client.get_credentials",
    "ليد_بيرفيكتيون_كلينت_كلينت_حدّث_كريدينتيالس": "lead_perfection.client.Client.update_credentials",
    "ليد_بيرفيكتيون_كوستوم_كوستوم": "lead_perfection.custom.Custom",
    "ليد_بيرفيكتيون_كوستوم_كوستوم_كوستوم_ابي_ميثود": "lead_perfection.custom.Custom.custom_api_method",
    "ليد_بيرفيكتيون_كوستوميرس_كوستوميرس": "lead_perfection.customers.Customers",
    "ليد_بيرفيكتيون_كوستوميرس_كوستوميرس_أضف_استدعاء_هيستوري": "lead_perfection.customers.Customers.add_call_history",
    "ليد_بيرفيكتيون_كوستوميرس_كوستوميرس_جلب_بروسبيكت_بيانات": "lead_perfection.customers.Customers.get_prospect_data",
    "ليد_بيرفيكتيون_كوستوميرس_كوستوميرس_جلب_جوب_ستاتوس_تشانجيس": "lead_perfection.customers.Customers.get_job_status_changes",
    "ليد_بيرفيكتيون_كوستوميرس_كوستوميرس_جلب_ساليس_ابوينتمينتس": "lead_perfection.customers.Customers.get_sales_appointments",
    "ليد_بيرفيكتيون_كوستوميرس_كوستوميرس_جلب_سيرفيك_ابوينتمينتس": "lead_perfection.customers.Customers.get_service_appointments",
    "ليد_بيرفيكتيون_كوستوميرس_كوستوميرس_جلب_كوستوميرس": "lead_perfection.customers.Customers.get_customers",
    "ليد_بيرفيكتيون_كوستوميرس_كوستوميرس_جلب_كوستوميرس_2": "lead_perfection.customers.Customers.get_customers2",
    "ليد_بيرفيكتيون_كوستوميرس_كوستوميرس_جلب_كوستوميرس_حسب_بروسبيكت_يد": "lead_perfection.customers.Customers.get_customers_by_prospect_id",
    "ليد_بيرفيكتيون_كوستوميرس_كوستوميرس_جلب_ليد": "lead_perfection.customers.Customers.get_lead",
    "ليد_بيرفيكتيون_كوستوميرس_كوستوميرس_جلب_ليد_معلومات": "lead_perfection.customers.Customers.get_lead_info",
    "ليد_بيرفيكتيون_كوستوميرس_كوستوميرس_جلب_ميليستونيس": "lead_perfection.customers.Customers.get_milestones",
    "ليد_بيرفيكتيون_كوستوميرس_كوستوميرس_حدّث_كوستومير": "lead_perfection.customers.Customers.update_customer",
    "ليد_بيرفيكتيون_ليدس_جلب_ليدس_سيتينجس": "lead_perfection.leads.get_leads_settings",
    "ليد_بيرفيكتيون_ليدس_جلب_ليدس_ينباوندس": "lead_perfection.leads.get_leads_inbounds",
    "ليد_بيرفيكتيون_ليدس_ليدس": "lead_perfection.leads.Leads",
    "ليد_بيرفيكتيون_ليدس_ليدس_أضف_سبيكتروم_ليد": "lead_perfection.leads.Leads.add_spectrum_lead",
    "ليد_بيرفيكتيون_ليدس_ليدس_جلب_سبيكتروم_ريسولتس": "lead_perfection.leads.Leads.get_spectrum_results",
    "ليد_بيرفيكتيون_ليدس_ليدس_جلب_ليد_بيانات": "lead_perfection.leads.Leads.get_lead_data",
    "ليد_بيرفيكتيون_ليدس_ليدس_جلب_ليدس_ساورك_سوب_بروموتير": "lead_perfection.leads.Leads.get_leads_source_sub_promoter",
    "ليد_بيرفيكتيون_ليدس_ليدس_جلب_ليدس_فوروارد_لوك": "lead_perfection.leads.Leads.get_leads_forward_look",
    "ليد_بيرفيكتيون_ليدس_ليدس_جلب_ليدس_كونفيرميد_ميساج": "lead_perfection.leads.Leads.get_leads_confirmed_message",
    "ليد_بيرفيكتيون_ليدس_ليدس_جلب_ينباوند_ليد_معلومات": "lead_perfection.leads.Leads.get_inbound_lead_info",
    "ليد_بيرفيكتيون_ليدس_ليدس_حدّث_ليدس_بيرسبيكتيف_ديتيل": "lead_perfection.leads.Leads.update_leads_perspective_detail",
    "ليد_بيرفيكتيون_ليدس_ليدس_ليد_أضف": "lead_perfection.leads.Leads.lead_add",
    "ليد_بيرفيكتيون_ليدس_ليدس_ليدس_لوجين_ميساج": "lead_perfection.leads.Leads.leads_login_message",
    "ليد_بيرفيكتيون_ملف_ملف": "lead_perfection.file.File",
    "ليد_بيرفيكتيون_ملف_ملف_دونلود_ويب_فيليس": "lead_perfection.file.File.download_web_files",
    "ليد_بيرفيكتيون_مينو_مينو": "lead_perfection.menu.Menu",
    "ليد_بيرفيكتيون_مينو_مينو_جلب_مينو": "lead_perfection.menu.Menu.get_menu",
    "ليد_بيرفيكتيون_وتيلس_ماك_بوست_ريكويست": "lead_perfection.utils.make_post_request",
    "ليد_بيرفيكتيون_وتيلس_ماك_جلب_ريكويست": "lead_perfection.utils.make_get_request",
    "ليد_بيرفيكتيون_وتيلس_هيديرس": "lead_perfection.utils.headers",
    "ليد_بيرفيكتيون_ينستالير_ينستالير": "lead_perfection.installer.Installer",
    "ليد_بيرفيكتيون_ينستالير_ينستالير_أضف_ينستالير_جوب_نوتيس": "lead_perfection.installer.Installer.add_installer_job_notes",
    "ليد_بيرفيكتيون_ينستالير_ينستالير_جلب_جوب_يماجيس": "lead_perfection.installer.Installer.get_job_images",
    "ليد_بيرفيكتيون_ينستالير_ينستالير_جلب_ينستالس_افتح": "lead_perfection.installer.Installer.get_installs_open",
    "ليد_بيرفيكتيون_ينستالير_ينستالير_جلب_ينستالير_إحصاءات": "lead_perfection.installer.Installer.get_installer_stats",
    "ليد_بيرفيكتيون_ينستالير_ينستالير_جلب_ينستالير_ابت_ديتيل": "lead_perfection.installer.Installer.get_installer_appt_detail",
    "ليد_بيرفيكتيون_ينستالير_ينستالير_جلب_ينستالير_ابت_كال": "lead_perfection.installer.Installer.get_installer_appt_cal",
    "ليد_بيرفيكتيون_ينستالير_ينستالير_جلب_ينستالير_ابت_يوم_قائمة": "lead_perfection.installer.Installer.get_installer_appt_day_list",
    "ليد_بيرفيكتيون_ينستالير_ينستالير_جلب_ينستالير_جوب_ديتيل": "lead_perfection.installer.Installer.get_installer_job_detail",
    "ليد_بيرفيكتيون_ينستالير_ينستالير_جلب_ينستالير_جوب_نوتيس": "lead_perfection.installer.Installer.get_installer_job_notes",
    "ليد_بيرفيكتيون_ينستالير_ينستالير_ينستالير_لوجين_ميساج": "lead_perfection.installer.Installer.installer_login_message",
}

LEAD_PERFECTION_CONSTS = {
}

IMPORT_MODULES = ['lead_perfection', 'lead_perfection.canvass', 'lead_perfection.client', 'lead_perfection.custom', 'lead_perfection.customers', 'lead_perfection.downloads', 'lead_perfection.file', 'lead_perfection.installer', 'lead_perfection.leads', 'lead_perfection.menu', 'lead_perfection.sales', 'lead_perfection.utils']
IMPORT_CHECK = r"(?<![\w.])(?:lead_perfection)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LEAD_PERFECTION_HELP = [
    "# lead_perfection - مكتبة lead_perfection للغة APL",
]

_LEAD_PERFECTION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lead_perfection_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LEAD_PERFECTION_CONSTS:
        return LEAD_PERFECTION_CONSTS[word]
    if word in LEAD_PERFECTION_FUNCS:
        return LEAD_PERFECTION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LEAD_PERFECTION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LEAD_PERFECTION_TOKEN.sub(_lead_perfection_replace, text)
