"""مولّد تلقائياً — مكتبة atlas_doc_parser لـ APL.

مكتبة atlas_doc_parser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية atlas_doc_parser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ATLAS_DOC_PARSER_FUNCS = {
    "اتلاس_دوك_بارسير_باثس_مسار_ينوم": "atlas_doc_parser.paths.PathEnum",
    "اتلاس_دوك_بارسير_باثس_مسار_ينوم_دير_هوم": "atlas_doc_parser.paths.PathEnum.dir_home",
    "اتلاس_دوك_بارسير_جين_كود_بوبليك_API": "atlas_doc_parser.gen_code.PublicAPI",
    "اتلاس_دوك_بارسير_جين_كود_جينيرات_ابي_بي": "atlas_doc_parser.gen_code.generate_api_py",
    "اتلاس_دوك_بارسير_جين_كود_سكان_كل_مودوليس": "atlas_doc_parser.gen_code.scan_all_modules",
    "اتلاس_دوك_بارسير_جين_كود_سكان_مودول_فور_بوبليك_ابيس": "atlas_doc_parser.gen_code.scan_module_for_public_apis",
    "اتلاس_دوك_بارسير_جين_كود_مين": "atlas_doc_parser.gen_code.main",
    "اتلاس_دوك_بارسير_فيندور_بيتيست_كوف_هيلبير_تيمب_كود": "atlas_doc_parser.vendor.pytest_cov_helper.temp_cwd",
    "اتلاس_دوك_بارسير_فيندور_بيتيست_كوف_هيلبير_شغّل_كوف_تيست": "atlas_doc_parser.vendor.pytest_cov_helper.run_cov_test",
    "اتلاس_دوك_بارسير_فيندور_بيتيست_كوف_هيلبير_شغّل_ونيت_تيست": "atlas_doc_parser.vendor.pytest_cov_helper.run_unit_test",
    "اتلاس_دوك_بارسير_مارك_ور_نود_أساس": "atlas_doc_parser.mark_or_node.Base",
    "اتلاس_دوك_بارسير_مارك_ور_نود_أساس_إلى_قاموس": "atlas_doc_parser.mark_or_node.Base.to_dict",
    "اتلاس_دوك_بارسير_مارك_ور_نود_أساس_إلى_كوارجس": "atlas_doc_parser.mark_or_node.Base.to_kwargs",
    "اتلاس_دوك_بارسير_مارك_ور_نود_أساس_جلب_فيلدس": "atlas_doc_parser.mark_or_node.Base.get_fields",
    "اتلاس_دوك_بارسير_مارك_ور_نود_أساس_فروم_قاموس": "atlas_doc_parser.mark_or_node.Base.from_dict",
    "اتلاس_دوك_بارسير_مارك_ور_نود_أساس_مارك": "atlas_doc_parser.mark_or_node.BaseMark",
    "اتلاس_دوك_بارسير_مارك_ور_نود_أساس_مارك_إلى_قاموس": "atlas_doc_parser.mark_or_node.BaseMark.to_dict",
    "اتلاس_دوك_بارسير_مارك_ور_نود_أساس_مارك_إلى_ماركدون": "atlas_doc_parser.mark_or_node.BaseMark.to_markdown",
    "اتلاس_دوك_بارسير_مارك_ور_نود_أساس_مارك_فروم_قاموس": "atlas_doc_parser.mark_or_node.BaseMark.from_dict",
    "اتلاس_دوك_بارسير_مارك_ور_نود_أساس_مارك_ور_نود": "atlas_doc_parser.mark_or_node.BaseMarkOrNode",
    "اتلاس_دوك_بارسير_مارك_ور_نود_أساس_مارك_ور_نود_هل_نوع_من": "atlas_doc_parser.mark_or_node.BaseMarkOrNode.is_type_of",
    "اتلاس_دوك_بارسير_مارك_ور_نود_أساس_نود": "atlas_doc_parser.mark_or_node.BaseNode",
    "اتلاس_دوك_بارسير_مارك_ور_نود_أساس_نود_إلى_قاموس": "atlas_doc_parser.mark_or_node.BaseNode.to_dict",
    "اتلاس_دوك_بارسير_مارك_ور_نود_أساس_نود_إلى_ماركدون": "atlas_doc_parser.mark_or_node.BaseNode.to_markdown",
    "اتلاس_دوك_بارسير_مارك_ور_نود_أساس_نود_فروم_قاموس": "atlas_doc_parser.mark_or_node.BaseNode.from_dict",
    "اتلاس_دوك_بارسير_مارك_ور_نود_أساس_هل_وبت": "atlas_doc_parser.mark_or_node.Base.is_opt",
    "اتلاس_دوك_بارسير_ماركدون_هيلبيرس_أضف_ستيل_إلى_ماركدون": "atlas_doc_parser.markdown_helpers.add_style_to_markdown",
    "اتلاس_دوك_بارسير_ماركدون_هيلبيرس_دوك_كونتينت_إلى_ماركدون": "atlas_doc_parser.markdown_helpers.doc_content_to_markdown",
    "اتلاس_دوك_بارسير_ماركدون_هيلبيرس_ستريب_داوبل_يمبتي_سطر": "atlas_doc_parser.markdown_helpers.strip_double_empty_line",
    "اتلاس_دوك_بارسير_ماركدون_هيلبيرس_كونتينت_إلى_ماركدون": "atlas_doc_parser.markdown_helpers.content_to_markdown",
    "اتلاس_دوك_بارسير_ماركس_بارس_مارك_بارس_مارك": "atlas_doc_parser.marks.parse_mark.parse_mark",
    "اتلاس_دوك_بارسير_ماركس_مارك_اليجنمينت_مارك_اليجنمينت": "atlas_doc_parser.marks.mark_alignment.MarkAlignment",
    "اتلاس_دوك_بارسير_ماركس_مارك_اليجنمينت_مارك_اليجنمينت_اترس": "atlas_doc_parser.marks.mark_alignment.MarkAlignmentAttrs",
    "اتلاس_دوك_بارسير_ماركس_مارك_انوتاتيون_انوتاتيون_نوع": "atlas_doc_parser.marks.mark_annotation.AnnotationType",
    "اتلاس_دوك_بارسير_ماركس_مارك_انوتاتيون_مارك_انوتاتيون": "atlas_doc_parser.marks.mark_annotation.MarkAnnotation",
    "اتلاس_دوك_بارسير_ماركس_مارك_انوتاتيون_مارك_انوتاتيون_اترس": "atlas_doc_parser.marks.mark_annotation.MarkAnnotationAttrs",
    "اتلاس_دوك_بارسير_ماركس_مارك_باكجراوند_كولور_مارك_باكجراوند_كولور": "atlas_doc_parser.marks.mark_background_color.MarkBackgroundColor",
    "اتلاس_دوك_بارسير_ماركس_مارك_باكجراوند_كولور_مارك_باكجراوند_كولور_اترس": "atlas_doc_parser.marks.mark_background_color.MarkBackgroundColorAttrs",
    "اتلاس_دوك_بارسير_ماركس_مارك_بريكاوت_مارك_بريكاوت": "atlas_doc_parser.marks.mark_breakout.MarkBreakout",
    "اتلاس_دوك_بارسير_ماركس_مارك_بريكاوت_مارك_بريكاوت_اترس": "atlas_doc_parser.marks.mark_breakout.MarkBreakoutAttrs",
    "اتلاس_دوك_بارسير_ماركس_مارك_بوردير_مارك_بوردير": "atlas_doc_parser.marks.mark_border.MarkBorder",
    "اتلاس_دوك_بارسير_ماركس_مارك_بوردير_مارك_بوردير_اترس": "atlas_doc_parser.marks.mark_border.MarkBorderAttrs",
    "اتلاس_دوك_بارسير_ماركس_مارك_بيانات_كونسومير_مارك_بيانات_كونسومير": "atlas_doc_parser.marks.mark_data_consumer.MarkDataConsumer",
    "اتلاس_دوك_بارسير_ماركس_مارك_بيانات_كونسومير_مارك_بيانات_كونسومير_اترس": "atlas_doc_parser.marks.mark_data_consumer.MarkDataConsumerAttrs",
    "اتلاس_دوك_بارسير_ماركس_مارك_سترونج_مارك_سترونج": "atlas_doc_parser.marks.mark_strong.MarkStrong",
    "اتلاس_دوك_بارسير_ماركس_مارك_سترونج_مارك_سترونج_إلى_ماركدون": "atlas_doc_parser.marks.mark_strong.MarkStrong.to_markdown",
    "اتلاس_دوك_بارسير_ماركس_مارك_ستريك_مارك_ستريك": "atlas_doc_parser.marks.mark_strike.MarkStrike",
    "اتلاس_دوك_بارسير_ماركس_مارك_ستريك_مارك_ستريك_إلى_ماركدون": "atlas_doc_parser.marks.mark_strike.MarkStrike.to_markdown",
    "اتلاس_دوك_بارسير_ماركس_مارك_سوبسوب_مارك_سوبسوب": "atlas_doc_parser.marks.mark_subsup.MarkSubsup",
    "اتلاس_دوك_بارسير_ماركس_مارك_سوبسوب_مارك_سوبسوب_اترس": "atlas_doc_parser.marks.mark_subsup.MarkSubsupAttrs",
    "اتلاس_دوك_بارسير_ماركس_مارك_فراجمينت_مارك_فراجمينت": "atlas_doc_parser.marks.mark_fragment.MarkFragment",
    "اتلاس_دوك_بارسير_ماركس_مارك_فراجمينت_مارك_فراجمينت_اترس": "atlas_doc_parser.marks.mark_fragment.MarkFragmentAttrs",
    "اتلاس_دوك_بارسير_ماركس_مارك_كود_مارك_كود": "atlas_doc_parser.marks.mark_code.MarkCode",
    "اتلاس_دوك_بارسير_ماركس_مارك_كود_مارك_كود_إلى_ماركدون": "atlas_doc_parser.marks.mark_code.MarkCode.to_markdown",
    "اتلاس_دوك_بارسير_ماركس_مارك_لينك_مارك_لينك": "atlas_doc_parser.marks.mark_link.MarkLink",
    "اتلاس_دوك_بارسير_ماركس_مارك_لينك_مارك_لينك_إلى_ماركدون": "atlas_doc_parser.marks.mark_link.MarkLink.to_markdown",
    "اتلاس_دوك_بارسير_ماركس_مارك_لينك_مارك_لينك_اترس": "atlas_doc_parser.marks.mark_link.MarkLinkAttrs",
    "اتلاس_دوك_بارسير_ماركس_مارك_نص_كولور_مارك_نص_كولور": "atlas_doc_parser.marks.mark_text_color.MarkTextColor",
    "اتلاس_دوك_بارسير_ماركس_مارك_نص_كولور_مارك_نص_كولور_اترس": "atlas_doc_parser.marks.mark_text_color.MarkTextColorAttrs",
    "اتلاس_دوك_بارسير_ماركس_مارك_ونديرلين_مارك_ونديرلين": "atlas_doc_parser.marks.mark_underline.MarkUnderline",
    "اتلاس_دوك_بارسير_ماركس_مارك_يم_مارك_يم": "atlas_doc_parser.marks.mark_em.MarkEm",
    "اتلاس_دوك_بارسير_ماركس_مارك_يم_مارك_يم_إلى_ماركدون": "atlas_doc_parser.marks.mark_em.MarkEm.to_markdown",
    "اتلاس_دوك_بارسير_ماركس_مارك_يندينتاتيون_مارك_يندينتاتيون": "atlas_doc_parser.marks.mark_indentation.MarkIndentation",
    "اتلاس_دوك_بارسير_ماركس_مارك_يندينتاتيون_مارك_يندينتاتيون_إلى_ماركدون": "atlas_doc_parser.marks.mark_indentation.MarkIndentation.to_markdown",
    "اتلاس_دوك_بارسير_ماركس_مارك_يندينتاتيون_مارك_يندينتاتيون_اترس": "atlas_doc_parser.marks.mark_indentation.MarkIndentationAttrs",
    "اتلاس_دوك_بارسير_نوديس_بارس_نود_بارس_نود": "atlas_doc_parser.nodes.parse_node.parse_node",
    "اتلاس_دوك_بارسير_نوديس_نود_باراجراف_نود_باراجراف": "atlas_doc_parser.nodes.node_paragraph.NodeParagraph",
    "اتلاس_دوك_بارسير_نوديس_نود_باراجراف_نود_باراجراف_إلى_ماركدون": "atlas_doc_parser.nodes.node_paragraph.NodeParagraph.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_باراجراف_نود_باراجراف_اترس": "atlas_doc_parser.nodes.node_paragraph.NodeParagraphAttrs",
    "اتلاس_دوك_بارسير_نوديس_نود_بانيل_نود_بانيل": "atlas_doc_parser.nodes.node_panel.NodePanel",
    "اتلاس_دوك_بارسير_نوديس_نود_بانيل_نود_بانيل_إلى_ماركدون": "atlas_doc_parser.nodes.node_panel.NodePanel.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_بانيل_نود_بانيل_اترس": "atlas_doc_parser.nodes.node_panel.NodePanelAttrs",
    "اتلاس_دوك_بارسير_نوديس_نود_بلوك_كارد_نود_بلوك_كارد": "atlas_doc_parser.nodes.node_block_card.NodeBlockCard",
    "اتلاس_دوك_بارسير_نوديس_نود_بلوك_كارد_نود_بلوك_كارد_إلى_ماركدون": "atlas_doc_parser.nodes.node_block_card.NodeBlockCard.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_بلوك_كارد_نود_بلوك_كارد_اترس": "atlas_doc_parser.nodes.node_block_card.NodeBlockCardAttrs",
    "اتلاس_دوك_بارسير_نوديس_نود_بلوك_كارد_نود_بلوك_كارد_اترس_داتاساورك": "atlas_doc_parser.nodes.node_block_card.NodeBlockCardAttrsDatasource",
    "اتلاس_دوك_بارسير_نوديس_نود_بلوك_كارد_نود_بلوك_كارد_اترس_داتاساورك_عرض": "atlas_doc_parser.nodes.node_block_card.NodeBlockCardAttrsDatasourceView",
    "اتلاس_دوك_بارسير_نوديس_نود_بلوكوت_نود_بلوكوت": "atlas_doc_parser.nodes.node_blockquote.NodeBlockquote",
    "اتلاس_دوك_بارسير_نوديس_نود_بلوكوت_نود_بلوكوت_إلى_ماركدون": "atlas_doc_parser.nodes.node_blockquote.NodeBlockquote.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_بلوكوت_نود_بلوكوت_اترس": "atlas_doc_parser.nodes.node_blockquote.NodeBlockquoteAttrs",
    "اتلاس_دوك_بارسير_نوديس_نود_بوليت_قائمة_نود_بوليت_قائمة": "atlas_doc_parser.nodes.node_bullet_list.NodeBulletList",
    "اتلاس_دوك_بارسير_نوديس_نود_بوليت_قائمة_نود_بوليت_قائمة_إلى_ماركدون": "atlas_doc_parser.nodes.node_bullet_list.NodeBulletList.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_تابل_رو_نود_تابل_رو": "atlas_doc_parser.nodes.node_table_row.NodeTableRow",
    "اتلاس_دوك_بارسير_نوديس_نود_تابل_رو_نود_تابل_رو_إلى_ماركدون": "atlas_doc_parser.nodes.node_table_row.NodeTableRow.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_تابل_رو_نود_تابل_رو_اترس": "atlas_doc_parser.nodes.node_table_row.NodeTableRowAttrs",
    "اتلاس_دوك_بارسير_نوديس_نود_تابل_سيل_نود_تابل_سيل": "atlas_doc_parser.nodes.node_table_cell.NodeTableCell",
    "اتلاس_دوك_بارسير_نوديس_نود_تابل_سيل_نود_تابل_سيل_إلى_ماركدون": "atlas_doc_parser.nodes.node_table_cell.NodeTableCell.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_تابل_سيل_نود_تابل_سيل_اترس": "atlas_doc_parser.nodes.node_table_cell.NodeTableCellAttrs",
    "اتلاس_دوك_بارسير_نوديس_نود_تابل_نود_تابل": "atlas_doc_parser.nodes.node_table.NodeTable",
    "اتلاس_دوك_بارسير_نوديس_نود_تابل_نود_تابل_إلى_ماركدون": "atlas_doc_parser.nodes.node_table.NodeTable.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_تابل_نود_تابل_اترس": "atlas_doc_parser.nodes.node_table.NodeTableAttrs",
    "اتلاس_دوك_بارسير_نوديس_نود_تابل_هيدير_نود_تابل_هيدير": "atlas_doc_parser.nodes.node_table_header.NodeTableHeader",
    "اتلاس_دوك_بارسير_نوديس_نود_تابل_هيدير_نود_تابل_هيدير_إلى_ماركدون": "atlas_doc_parser.nodes.node_table_header.NodeTableHeader.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_تابل_هيدير_نود_تابل_هيدير_اترس": "atlas_doc_parser.nodes.node_table_header.NodeTableHeaderAttrs",
    "اتلاس_دوك_بارسير_نوديس_نود_تاريخ_نود_تاريخ": "atlas_doc_parser.nodes.node_date.NodeDate",
    "اتلاس_دوك_بارسير_نوديس_نود_تاريخ_نود_تاريخ_إلى_ماركدون": "atlas_doc_parser.nodes.node_date.NodeDate.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_تاريخ_نود_تاريخ_اترس": "atlas_doc_parser.nodes.node_date.NodeDateAttrs",
    "اتلاس_دوك_بارسير_نوديس_نود_تاسك_عنصر_نود_تاسك_عنصر": "atlas_doc_parser.nodes.node_task_item.NodeTaskItem",
    "اتلاس_دوك_بارسير_نوديس_نود_تاسك_عنصر_نود_تاسك_عنصر_إلى_ماركدون": "atlas_doc_parser.nodes.node_task_item.NodeTaskItem.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_تاسك_عنصر_نود_تاسك_عنصر_اترس": "atlas_doc_parser.nodes.node_task_item.NodeTaskItemAttrs",
    "اتلاس_دوك_بارسير_نوديس_نود_تاسك_قائمة_نود_تاسك_قائمة": "atlas_doc_parser.nodes.node_task_list.NodeTaskList",
    "اتلاس_دوك_بارسير_نوديس_نود_تاسك_قائمة_نود_تاسك_قائمة_إلى_ماركدون": "atlas_doc_parser.nodes.node_task_list.NodeTaskList.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_تاسك_قائمة_نود_تاسك_قائمة_اترس": "atlas_doc_parser.nodes.node_task_list.NodeTaskListAttrs",
    "اتلاس_دوك_بارسير_نوديس_نود_دوك_نود_دوك": "atlas_doc_parser.nodes.node_doc.NodeDoc",
    "اتلاس_دوك_بارسير_نوديس_نود_دوك_نود_دوك_إلى_ماركدون": "atlas_doc_parser.nodes.node_doc.NodeDoc.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_ديسيسيون_عنصر_نود_ديسيسيون_عنصر": "atlas_doc_parser.nodes.node_decision_item.NodeDecisionItem",
    "اتلاس_دوك_بارسير_نوديس_نود_ديسيسيون_عنصر_نود_ديسيسيون_عنصر_إلى_ماركدون": "atlas_doc_parser.nodes.node_decision_item.NodeDecisionItem.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_ديسيسيون_عنصر_نود_ديسيسيون_عنصر_اترس": "atlas_doc_parser.nodes.node_decision_item.NodeDecisionItemAttrs",
    "اتلاس_دوك_بارسير_نوديس_نود_ديسيسيون_قائمة_نود_ديسيسيون_قائمة": "atlas_doc_parser.nodes.node_decision_list.NodeDecisionList",
    "اتلاس_دوك_بارسير_نوديس_نود_ديسيسيون_قائمة_نود_ديسيسيون_قائمة_إلى_ماركدون": "atlas_doc_parser.nodes.node_decision_list.NodeDecisionList.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_ديسيسيون_قائمة_نود_ديسيسيون_قائمة_اترس": "atlas_doc_parser.nodes.node_decision_list.NodeDecisionListAttrs",
    "اتلاس_دوك_بارسير_نوديس_نود_رول_نود_رول": "atlas_doc_parser.nodes.node_rule.NodeRule",
    "اتلاس_دوك_بارسير_نوديس_نود_رول_نود_رول_إلى_ماركدون": "atlas_doc_parser.nodes.node_rule.NodeRule.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_رول_نود_رول_اترس": "atlas_doc_parser.nodes.node_rule.NodeRuleAttrs",
    "اتلاس_دوك_بارسير_نوديس_نود_ستاتوس_نود_ستاتوس": "atlas_doc_parser.nodes.node_status.NodeStatus",
    "اتلاس_دوك_بارسير_نوديس_نود_ستاتوس_نود_ستاتوس_إلى_ماركدون": "atlas_doc_parser.nodes.node_status.NodeStatus.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_ستاتوس_نود_ستاتوس_اترس": "atlas_doc_parser.nodes.node_status.NodeStatusAttrs",
    "اتلاس_دوك_بارسير_نوديس_نود_قائمة_عنصر_نود_قائمة_عنصر": "atlas_doc_parser.nodes.node_list_item.NodeListItem",
    "اتلاس_دوك_بارسير_نوديس_نود_قائمة_عنصر_نود_قائمة_عنصر_إلى_ماركدون": "atlas_doc_parser.nodes.node_list_item.NodeListItem.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_قائمة_عنصر_نود_قائمة_عنصر_اترس": "atlas_doc_parser.nodes.node_list_item.NodeListItemAttrs",
    "اتلاس_دوك_بارسير_نوديس_نود_كابتيون_نود_كابتيون": "atlas_doc_parser.nodes.node_caption.NodeCaption",
    "اتلاس_دوك_بارسير_نوديس_نود_كابتيون_نود_كابتيون_إلى_ماركدون": "atlas_doc_parser.nodes.node_caption.NodeCaption.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_كابتيون_نود_كابتيون_اترس": "atlas_doc_parser.nodes.node_caption.NodeCaptionAttrs",
    "اتلاس_دوك_بارسير_نوديس_نود_كود_بلوك_نود_كود_بلوك": "atlas_doc_parser.nodes.node_code_block.NodeCodeBlock",
    "اتلاس_دوك_بارسير_نوديس_نود_كود_بلوك_نود_كود_بلوك_إلى_ماركدون": "atlas_doc_parser.nodes.node_code_block.NodeCodeBlock.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_كود_بلوك_نود_كود_بلوك_اترس": "atlas_doc_parser.nodes.node_code_block.NodeCodeBlockAttrs",
    "اتلاس_دوك_بارسير_نوديس_نود_ميديا_جمّع_نود_ميديا_جمّع": "atlas_doc_parser.nodes.node_media_group.NodeMediaGroup",
    "اتلاس_دوك_بارسير_نوديس_نود_ميديا_جمّع_نود_ميديا_جمّع_إلى_ماركدون": "atlas_doc_parser.nodes.node_media_group.NodeMediaGroup.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_ميديا_سينجل_نود_ميديا_سينجل": "atlas_doc_parser.nodes.node_media_single.NodeMediaSingle",
    "اتلاس_دوك_بارسير_نوديس_نود_ميديا_سينجل_نود_ميديا_سينجل_إلى_ماركدون": "atlas_doc_parser.nodes.node_media_single.NodeMediaSingle.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_ميديا_سينجل_نود_ميديا_سينجل_اترس": "atlas_doc_parser.nodes.node_media_single.NodeMediaSingleAttrs",
    "اتلاس_دوك_بارسير_نوديس_نود_ميديا_نود_ميديا": "atlas_doc_parser.nodes.node_media.NodeMedia",
    "اتلاس_دوك_بارسير_نوديس_نود_ميديا_نود_ميديا_إلى_ماركدون": "atlas_doc_parser.nodes.node_media.NodeMedia.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_ميديا_نود_ميديا_اترس": "atlas_doc_parser.nodes.node_media.NodeMediaAttrs",
    "اتلاس_دوك_بارسير_نوديس_نود_ميديا_نود_ميديا_اترس_هل_لينك_نوع": "atlas_doc_parser.nodes.node_media.NodeMediaAttrs.is_link_type",
    "اتلاس_دوك_بارسير_نوديس_نود_ميديا_نود_ميديا_اترس_هل_ملف_نوع": "atlas_doc_parser.nodes.node_media.NodeMediaAttrs.is_file_type",
    "اتلاس_دوك_بارسير_نوديس_نود_ميديا_نود_ميديا_اترس_هل_يكستيرنال_نوع": "atlas_doc_parser.nodes.node_media.NodeMediaAttrs.is_external_type",
    "اتلاس_دوك_بارسير_نوديس_نود_ميديا_ينلين_نود_ميديا_ينلين": "atlas_doc_parser.nodes.node_media_inline.NodeMediaInline",
    "اتلاس_دوك_بارسير_نوديس_نود_ميديا_ينلين_نود_ميديا_ينلين_إلى_ماركدون": "atlas_doc_parser.nodes.node_media_inline.NodeMediaInline.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_ميديا_ينلين_نود_ميديا_ينلين_اترس": "atlas_doc_parser.nodes.node_media_inline.NodeMediaInlineAttrs",
    "اتلاس_دوك_بارسير_نوديس_نود_مينتيون_نود_مينتيون": "atlas_doc_parser.nodes.node_mention.NodeMention",
    "اتلاس_دوك_بارسير_نوديس_نود_مينتيون_نود_مينتيون_إلى_ماركدون": "atlas_doc_parser.nodes.node_mention.NodeMention.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_مينتيون_نود_مينتيون_اترس": "atlas_doc_parser.nodes.node_mention.NodeMentionAttrs",
    "اتلاس_دوك_بارسير_نوديس_نود_نص_نود_نص": "atlas_doc_parser.nodes.node_text.NodeText",
    "اتلاس_دوك_بارسير_نوديس_نود_نص_نود_نص_إلى_ماركدون": "atlas_doc_parser.nodes.node_text.NodeText.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_نيستيد_يكسباند_نود_نيستيد_يكسباند": "atlas_doc_parser.nodes.node_nested_expand.NodeNestedExpand",
    "اتلاس_دوك_بارسير_نوديس_نود_نيستيد_يكسباند_نود_نيستيد_يكسباند_إلى_ماركدون": "atlas_doc_parser.nodes.node_nested_expand.NodeNestedExpand.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_نيستيد_يكسباند_نود_نيستيد_يكسباند_اترس": "atlas_doc_parser.nodes.node_nested_expand.NodeNestedExpandAttrs",
    "اتلاس_دوك_بارسير_نوديس_نود_هارد_بريك_نود_هارد_بريك": "atlas_doc_parser.nodes.node_hard_break.NodeHardBreak",
    "اتلاس_دوك_بارسير_نوديس_نود_هارد_بريك_نود_هارد_بريك_إلى_ماركدون": "atlas_doc_parser.nodes.node_hard_break.NodeHardBreak.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_هارد_بريك_نود_هارد_بريك_اترس": "atlas_doc_parser.nodes.node_hard_break.NodeHardBreakAttrs",
    "اتلاس_دوك_بارسير_نوديس_نود_هيدينج_نود_هيدينج": "atlas_doc_parser.nodes.node_heading.NodeHeading",
    "اتلاس_دوك_بارسير_نوديس_نود_هيدينج_نود_هيدينج_إلى_ماركدون": "atlas_doc_parser.nodes.node_heading.NodeHeading.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_هيدينج_نود_هيدينج_اترس": "atlas_doc_parser.nodes.node_heading.NodeHeadingAttrs",
    "اتلاس_دوك_بارسير_نوديس_نود_ورديريد_قائمة_نود_ورديريد_قائمة": "atlas_doc_parser.nodes.node_ordered_list.NodeOrderedList",
    "اتلاس_دوك_بارسير_نوديس_نود_ورديريد_قائمة_نود_ورديريد_قائمة_إلى_ماركدون": "atlas_doc_parser.nodes.node_ordered_list.NodeOrderedList.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_ورديريد_قائمة_نود_ورديريد_قائمة_اترس": "atlas_doc_parser.nodes.node_ordered_list.NodeOrderedListAttrs",
    "اتلاس_دوك_بارسير_نوديس_نود_يكسباند_نود_يكسباند": "atlas_doc_parser.nodes.node_expand.NodeExpand",
    "اتلاس_دوك_بارسير_نوديس_نود_يكسباند_نود_يكسباند_إلى_ماركدون": "atlas_doc_parser.nodes.node_expand.NodeExpand.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_يكسباند_نود_يكسباند_اترس": "atlas_doc_parser.nodes.node_expand.NodeExpandAttrs",
    "اتلاس_دوك_بارسير_نوديس_نود_يكستينسيون_نود_يكستينسيون": "atlas_doc_parser.nodes.node_extension.NodeExtension",
    "اتلاس_دوك_بارسير_نوديس_نود_يكستينسيون_نود_يكستينسيون_إلى_ماركدون": "atlas_doc_parser.nodes.node_extension.NodeExtension.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_يكستينسيون_نود_يكستينسيون_اترس": "atlas_doc_parser.nodes.node_extension.NodeExtensionAttrs",
    "اتلاس_دوك_بارسير_نوديس_نود_يمبيد_كارد_نود_يمبيد_كارد": "atlas_doc_parser.nodes.node_embed_card.NodeEmbedCard",
    "اتلاس_دوك_بارسير_نوديس_نود_يمبيد_كارد_نود_يمبيد_كارد_إلى_ماركدون": "atlas_doc_parser.nodes.node_embed_card.NodeEmbedCard.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_يمبيد_كارد_نود_يمبيد_كارد_اترس": "atlas_doc_parser.nodes.node_embed_card.NodeEmbedCardAttrs",
    "اتلاس_دوك_بارسير_نوديس_نود_يموجي_نود_يموجي": "atlas_doc_parser.nodes.node_emoji.NodeEmoji",
    "اتلاس_دوك_بارسير_نوديس_نود_يموجي_نود_يموجي_إلى_ماركدون": "atlas_doc_parser.nodes.node_emoji.NodeEmoji.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_يموجي_نود_يموجي_اترس": "atlas_doc_parser.nodes.node_emoji.NodeEmojiAttrs",
    "اتلاس_دوك_بارسير_نوديس_نود_ينلين_كارد_نود_ينلين_كارد": "atlas_doc_parser.nodes.node_inline_card.NodeInlineCard",
    "اتلاس_دوك_بارسير_نوديس_نود_ينلين_كارد_نود_ينلين_كارد_إلى_ماركدون": "atlas_doc_parser.nodes.node_inline_card.NodeInlineCard.to_markdown",
    "اتلاس_دوك_بارسير_نوديس_نود_ينلين_كارد_نود_ينلين_كارد_اترس": "atlas_doc_parser.nodes.node_inline_card.NodeInlineCardAttrs",
    "اتلاس_دوك_بارسير_نوع_ينوم_تشيك_نوع_طابق": "atlas_doc_parser.type_enum.check_type_match",
    "اتلاس_دوك_بارسير_نوع_ينوم_نوع_ينوم": "atlas_doc_parser.type_enum.TypeEnum",
    "اتلاس_دوك_بارسير_يكسك_بارام_خطأ": "atlas_doc_parser.exc.ParamError",
    "اتلاس_دوك_بارسير_يكسك_ونيمبليمينتيد_نوع_خطأ": "atlas_doc_parser.exc.UnimplementedTypeError",
}

ATLAS_DOC_PARSER_CONSTS = {
    "اتلاس_دوك_بارسير_ابي_TAB": "atlas_doc_parser.api.TAB",
    "اتلاس_دوك_بارسير_باثس_باكاج_NAME": "atlas_doc_parser.paths.PACKAGE_NAME",
    "اتلاس_دوك_بارسير_سيتينجس_WARN_ونيمبليمينتيد_TYPE": "atlas_doc_parser.settings.WARN_UNIMPLEMENTED_TYPE",
    "اتلاس_دوك_بارسير_كونستانتس_TAB": "atlas_doc_parser.constants.TAB",
}

IMPORT_MODULES = ['atlas_doc_parser', 'atlas_doc_parser.api', 'atlas_doc_parser.constants', 'atlas_doc_parser.exc', 'atlas_doc_parser.gen_code', 'atlas_doc_parser.mark_or_node', 'atlas_doc_parser.markdown_helpers', 'atlas_doc_parser.marks.mark_alignment', 'atlas_doc_parser.marks.mark_annotation', 'atlas_doc_parser.marks.mark_background_color', 'atlas_doc_parser.marks.mark_border', 'atlas_doc_parser.marks.mark_breakout', 'atlas_doc_parser.marks.mark_code', 'atlas_doc_parser.marks.mark_data_consumer', 'atlas_doc_parser.marks.mark_em', 'atlas_doc_parser.marks.mark_fragment', 'atlas_doc_parser.marks.mark_indentation', 'atlas_doc_parser.marks.mark_link', 'atlas_doc_parser.marks.mark_strike', 'atlas_doc_parser.marks.mark_strong', 'atlas_doc_parser.marks.mark_subsup', 'atlas_doc_parser.marks.mark_text_color', 'atlas_doc_parser.marks.mark_underline', 'atlas_doc_parser.marks.parse_mark', 'atlas_doc_parser.nodes.node_block_card', 'atlas_doc_parser.nodes.node_blockquote', 'atlas_doc_parser.nodes.node_bullet_list', 'atlas_doc_parser.nodes.node_caption', 'atlas_doc_parser.nodes.node_code_block', 'atlas_doc_parser.nodes.node_date', 'atlas_doc_parser.nodes.node_decision_item', 'atlas_doc_parser.nodes.node_decision_list', 'atlas_doc_parser.nodes.node_doc', 'atlas_doc_parser.nodes.node_embed_card', 'atlas_doc_parser.nodes.node_emoji', 'atlas_doc_parser.nodes.node_expand', 'atlas_doc_parser.nodes.node_extension', 'atlas_doc_parser.nodes.node_hard_break', 'atlas_doc_parser.nodes.node_heading', 'atlas_doc_parser.nodes.node_inline_card', 'atlas_doc_parser.nodes.node_list_item', 'atlas_doc_parser.nodes.node_media', 'atlas_doc_parser.nodes.node_media_group', 'atlas_doc_parser.nodes.node_media_inline', 'atlas_doc_parser.nodes.node_media_single', 'atlas_doc_parser.nodes.node_mention', 'atlas_doc_parser.nodes.node_nested_expand', 'atlas_doc_parser.nodes.node_ordered_list', 'atlas_doc_parser.nodes.node_panel', 'atlas_doc_parser.nodes.node_paragraph', 'atlas_doc_parser.nodes.node_rule', 'atlas_doc_parser.nodes.node_status', 'atlas_doc_parser.nodes.node_table', 'atlas_doc_parser.nodes.node_table_cell', 'atlas_doc_parser.nodes.node_table_header', 'atlas_doc_parser.nodes.node_table_row', 'atlas_doc_parser.nodes.node_task_item', 'atlas_doc_parser.nodes.node_task_list', 'atlas_doc_parser.nodes.node_text', 'atlas_doc_parser.nodes.parse_node', 'atlas_doc_parser.paths', 'atlas_doc_parser.settings', 'atlas_doc_parser.type_enum', 'atlas_doc_parser.vendor.pytest_cov_helper']
IMPORT_CHECK = r"(?<![\w.])(?:atlas_doc_parser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ATLAS_DOC_PARSER_HELP = [
    "# atlas_doc_parser - مكتبة atlas_doc_parser للغة APL",
]

_ATLAS_DOC_PARSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _atlas_doc_parser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ATLAS_DOC_PARSER_CONSTS:
        return ATLAS_DOC_PARSER_CONSTS[word]
    if word in ATLAS_DOC_PARSER_FUNCS:
        return ATLAS_DOC_PARSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ATLAS_DOC_PARSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ATLAS_DOC_PARSER_TOKEN.sub(_atlas_doc_parser_replace, text)
