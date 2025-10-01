from odoo import api, SUPERUSER_ID
from odoo.exceptions import ValidationError

def uninstall_hook(env):
    xml_ids_to_remove = [
        'ti_rtd_report.T18S_Exempt_Sales_Transactions',
        'ti_rtd_report.T42_Export_of_Services',
        'ti_rtd_report.T43_Export_of_goods',
        'ti_rtd_report.T19_RCT_Sales',
        'ti_rtd_report.T21_Reverse_Charges_Reduced_Rate',
        'ti_rtd_report.T3_135_Sales',
        'ti_rtd_report.T24_Reduced_rated_purchases_from_suppliers_EC_Services_13_RC',
        'ti_rtd_report.T38_Import_Services_Reverse_Charges',
        'ti_rtd_report.T1_23pct_Standard_Rate_Sales',
        'ti_rtd_report.T60_Import_Services_23pct_RC',
        'ti_rtd_report.T61_Import_Goods_23pct_RC',
        'ti_rtd_report.T46_Zero_Rate_ROW_Import_Resale_Postponed_VAT_Goods',
        'ti_rtd_report.T47_Zero_Rate_ROW_Import_NonResale_Postponed_VAT_Goods',
        'ti_rtd_report.T48_Reduced_Rate_ROW_Import_Resale_Postponed_VAT_Services',
        'ti_rtd_report.T49_Reduced_Rate_ROW_Import_NonResale_Postponed_VAT_Services',
        'ti_rtd_report.T8_Standard_Rated_EC_Goods_23pct_RC',
        'ti_rtd_report.T44_Standard_Rate_23pct_ROW_Import_Resale_Postponed_VAT_RC_Goods',
        'ti_rtd_report.T45_Standard_Rate_23pct_ROW_Import_NonResale_Postponed_VAT_RC_Goods',
        'ti_rtd_report.T4_135pct_Purchases_for_Resale_Services',
        'ti_rtd_report.T2_23pct_Standard_Rate_Purchase_for_Resale_Goods',
        'ti_rtd_report.T18_Exempt_Transactions',
        'ti_rtd_report.T0_Zero_Rated',
        'ti_rtd_report.T7_135_purchases_not_for_resale',
        'ti_rtd_report.T12_9_purchases_not_for_resale',
        'ti_rtd_report.T6_23pct_Standard_Purchases_Not_For_Resale',
        'ti_rtd_report.T40_Import_of_Goods_Outside_EU_VAT_Paid_Point_of_Entry',
        'ti_rtd_report.rtd_report',
        'ti_rtd_report.vat_return',
    ]

    for xml_id in xml_ids_to_remove:
        record = env.ref(xml_id, raise_if_not_found=False)
        if record:
            record_name = f"({record.display_name})"
            try:
                record.unlink()
            except Exception as e:
                raise ValidationError(
                    f"This app cannot be uninstalled because the record is still in use:\n\n{record_name}\n\n{str(e)}"
                )
