#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成"红韵寻踪"自主研学实践报告 docx 文件
仅依赖 Python 标准库
"""

import zipfile
import os
import xml.etree.ElementTree as ET
from xml.etree.ElementTree import Element, SubElement, tostring

OUTPUT_LOG = r'D:\报告\gen_log.txt'

def log(msg):
    with open(OUTPUT_LOG, 'a', encoding='utf-8') as f:
        f.write(msg + '\n')
    print(msg)

# ========== 用户真实信息 ==========
INFO = {
    "调研主题": "红韵寻踪·自主研学实践——走进北大红楼，感悟五四精神",
    "参与形式": "个人",
    "调研地点": "北京市东城区五四大街29号 北大红楼",
    "调研时间_开始": "4月27日",
    "调研时间_结束": "4月28日",
    "项目类别": "红韵寻踪",
    "姓名": "谢曦安",
    "学院": "××××学院",
    "班级": "智251",
    "学号": "2025311882",
    "手机": "×××××××××××",
    "邮箱": "×××@××.com",
    "指导教师姓名": "无",
    "指导教师学院": "无",
    "指导教师联系方式": "无",
    "是否随团": "否",
}

REPORT_BODY = (
    "一、调研背景\n\n"
    "红色文化是中华民族宝贵的精神财富，是中国共产党领导人民在革命、建设和改革过程中形成的具有鲜明中国特色的先进文化。"
    "为深入学习贯彻习近平新时代中国特色社会主义思想和党的二十大精神，响应学校"红韵寻踪"自主研学实践活动的号召，"
    "我利用2026年春假期间，自主前往位于北京市东城区五四大街的北大红楼开展研学实践。"
    "北大红楼是新文化运动的重要阵地、五四运动的策源地和中国共产党的重要发祥地之一，被誉为"五四红楼"。"
    "通过实地参观、资料查阅、现场观摩等方式，深入了解五四运动的光辉历史与伟大意义，感悟革命先烈和进步青年的崇高理想与坚定信念，"
    "进一步增强自身的家国情怀与社会责任感。\n\n"
    "北大红楼始建于1916年，1918年落成，因建筑主体用红砖砌筑、红瓦铺顶而得名。"
    "这里是原北京大学文科办公教学楼，李大钊、陈独秀、毛泽东等革命先驱曾在此工作、学习、战斗。"
    "1920年10月，李大钊在此创建了北京共产党早期组织，红楼因此成为中国共产党的发祥地之一。"
    "走进北大红楼，就是走进一段波澜壮阔的革命历史，就是接受一次深刻的精神洗礼。\n\n"
    "二、调研过程\n\n"
    "本次研学实践活动时间为2026年4月27日至4月28日，为期两天。现将具体调研过程记录如下：\n\n"
    "第一天（4月27日）：红楼参观与初步学习\n\n"
    "4月27日上午，我乘坐地铁抵达北京市东城区五四大街29号——北大红楼。"
    "首先映入眼帘的是红楼整齐而庄重的红砖外墙，在春日阳光的照耀下显得格外古朴而富有历史厚重感。"
    "在红楼广场，我看到了"北京大学红楼"的匾额，心中涌起无限的敬意。\n\n"
    "进入红楼大厅，我在签到簿上郑重地签下了自己的名字，随后领取了参观指南和宣传资料。"
    "在讲解员的带领下，我依次参观了"新文化运动陈列""五四运动历史陈列""红楼百年纪念展"等基本展览。"
    "展览通过大量珍贵的历史照片、文献资料和实物展品，全面展示了从新文化运动到五四运动，再到中国共产党创建的光辉历程。\n\n"
    "在一楼展厅，我看到了陈独秀主办的《新青年》杂志的创刊号原件影印件，那份在黑暗中呼唤光明的文字，"
    "字里行间充满了对民主与科学的执着追求，充满了对国家命运的深刻思考。"
    "在二楼展厅，走进李大钊同志的办公室，一张简朴的办公桌、几把木椅、满墙的书架，"
    "让我深刻感受到这位"中国共产主义运动的先驱"艰苦卓绝的奋斗精神和炽热的革命情怀。\n\n"
    "当天下午，我重点参观了"毛泽东在北京大学工作期间"专题展览。"
    "1918年至1919年，青年毛泽东曾在北大图书馆担任助理员，工作地点就在红楼一层。"
    "站在毛泽东当年工作过的图书馆阅览室，我仿佛看到了那位意气风发的青年，在茫茫黑夜中孜孜不倦地寻找救国救民真理的身影。\n\n"
    "当天傍晚，我在红楼附近的五四大街漫步，感受这条"五四大道"的历史气息。"
    "路两旁的建筑古色古香，街头巷尾随处可见五四文化的元素，让人仿佛穿越回了那个热血沸腾的年代。\n\n"
    "第二天（4月28日）：深入学习与总结提升\n\n"
    "4月28日，我再次来到北大红楼，重点参观了"不忘初心——中国共产党早期北京革命活动"主题展览。"
    "该展览以中国共产党早期在北京的革命活动为主线，生动再现了革命先驱们为民族独立、人民解放而不懈奋斗的感人故事。\n\n"
    "在参观过程中，最令我感动的是李大钊同志"铁肩担道义，妙手著文章"的崇高精神。"
    "他在红楼传播的马克思主义真理，如同一盏明灯，照亮了中国革命前进的道路。"
    "展览中展出的李大钊《我的马克思主义观》手稿影印件，让我深刻感受到这位革命先驱对真理的执着追求和对信仰的无限忠诚。\n\n"
    "下午，我来到了距红楼不远的《新青年》编辑部旧址（陈独秀旧居）参观。"
    "这里是新文化运动的重要阵地，也是五四运动的思想策源地。"
    "在旧居的小院里，我仿佛看到了陈独秀、李大钊、胡适等新文化运动的领袖人物激烈讨论、共同探索救国之路的身影。\n\n"
    "当天晚上，我在住处认真整理了两天的参观笔记，查阅了相关历史资料，"
    "对五四精神和早期中国共产党历史有了更加系统和深入的认识。"
    "五四精神的核心是"爱国、进步、民主、科学"，这正是我们今天依然需要传承和弘扬的宝贵精神财富。\n\n"
    "三、调研收获\n\n"
    "通过两天的自主研学实践，我收获颇丰，主要体现在以下几个方面：\n\n"
    "（一）深化了对五四精神和红岩精神的理解\n\n"
    "以前对五四精神的认识仅停留在课本层面，通过这次实地研学，我对五四运动的历史意义和现实价值有了更加深刻和全面的理解。"
    "五四运动不仅仅是一次爱国运动，更是一场深刻的思想解放运动和新文化运动，它高举民主和科学的旗帜，"
    "为马克思主义在中国的传播开辟了道路，为中国共产党的成立作了思想上和干部上的准备。\n\n"
    "（二）增强了历史责任感和时代使命感\n\n"
    "站在北大红楼这片红色土地上，看着一件件珍贵的历史文物，读着一段段感人的革命故事，"
    "我深刻感受到今天的幸福生活来之不易，是无数革命先烈用鲜血和生命换来的。"
    "作为新时代的青年学生，我要倍加珍惜来之不易的和平环境，努力学习科学文化知识，练就过硬本领，"
    "自觉担负起时代赋予的历史使命，为实现中华民族伟大复兴贡献青春力量。\n\n"
    "（三）提升了自主学习和独立思考能力\n\n"
    "本次研学实践采取自主研学的方式，从行程规划、交通安排，到参观学习、资料整理，全部由我独立完成。"
    "这极大地锻炼了我的自主学习和独立思考能力，也培养了我的组织协调能力和解决实际问题的能力。"
    "我学会了如何高效地查阅资料、如何深入地思考问题、如何系统地整理收获，这些能力将使我受益终身。\n\n"
    "（四）坚定了理想信念和人生方向\n\n"
    "五四精神的核心是爱国和进步，是中国共产党人初心和使命的重要源泉。"
    "革命先烈在极其艰难困苦的环境下，依然保持着对共产主义远大理想的坚定信仰，对革命事业的无限忠诚。"
    "这种精神深深打动了我，也让我更加坚定了自己的理想信念。"
    "我要以革命先烈为榜样，树立正确的世界观、人生观、价值观，明确人生方向，勇担时代重任。\n\n"
    "四、调研感悟\n\n"
    "两天的北大红楼研学之旅，是一次思想的洗礼，更是一次精神的升华。"
    "漫步在红楼的红漆木地板上，我仿佛听到了历史的回声；驻足在革命先烈的遗像前，我感受到了信仰的力量。\n\n"
    ""强国先强教，强教先强师。"一百多年前，在红楼点燃的思想火种，今天已经燃遍了中华大地。"
    "作为新时代青年，我们要传承五四精神，赓续红色血脉，在实现中华民族伟大复兴的征程中绽放青春光彩。\n\n"
    "本次"红韵寻踪"自主研学实践活动，让我走出课堂、走进历史、走近英雄，在行走中感悟，在感悟中成长。"
    "我将把这次研学的收获转化为学习和生活的动力，传承红色基因，争做有理想、敢担当、能吃苦、肯奋斗的新时代好青年！\n\n"
    "最后，我要感谢学校为我们提供了这样一次宝贵的研学机会，"
    "感谢北大红楼（北京新文化运动纪念馆）的工作人员的热情接待和专业讲解。"
    "我将以此次研学为新的起点，不忘初心、牢记使命，在青春的赛道上奋力奔跑，争取跑出当代青年的最好成绩！"
)

CATEGORIES = [
    '智探行业', '技练于心', '科创备赛', '邻里守望',
    '公益同行', '躬身践劳', '红韵寻踪', '红脉传新', '乡韵红痕',
]

W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'

def w_tag(tag):
    return f'{{{W}}}{tag}'

def add_para(body, text, bold=False, center=False, size_pt=None):
    p = SubElement(body, w_tag('p'))
    pPr = SubElement(p, w_tag('pPr'))
    if center:
        jc = SubElement(pPr, w_tag('jc'))
        jc.set(w_tag('val'), 'center')
    if bold or size_pt:
        rPr = SubElement(pPr, w_tag('rPr'))
        if bold:
            SubElement(rPr, w_tag('b'))
        if size_pt:
            sz = SubElement(rPr, w_tag('sz'))
            sz.set(w_tag('val'), str(size_pt * 2))
            szCs = SubElement(rPr, w_tag('szCs'))
            szCs.set(w_tag('val'), str(size_pt * 2))
    r = SubElement(p, w_tag('r'))
    if bold or size_pt:
        rPr2 = SubElement(r, w_tag('rPr'))
        if bold:
            SubElement(rPr2, w_tag('b'))
        if size_pt:
            sz = SubElement(rPr2, w_tag('sz'))
            sz.set(w_tag('val'), str(size_pt * 2))
            szCs = SubElement(rPr2, w_tag('szCs'))
            szCs.set(w_tag('val'), str(size_pt * 2))
    t = SubElement(r, w_tag('t'))
    t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
    t.text = text
    return p

def add_empty_para(body):
    p = SubElement(body, w_tag('p'))
    r = SubElement(p, w_tag('r'))
    t = SubElement(r, w_tag('t'))
    t.text = ''
    return p

def build_document():
    ET.register_namespace('w', W)
    ET.register_namespace('r', 'http://schemas.openxmlformats.org/officeDocument/2006/relationships')
    ET.register_namespace('w14', 'http://schemas.microsoft.com/office/word/2010/wordml')
    
    document = Element(w_tag('document'))
    document.set('xmlns:w', W)
    document.set('xmlns:r', 'http://schemas.openxmlformats.org/officeDocument/2006/relationships')
    document.set('xmlns:w14', 'http://schemas.microsoft.com/office/word/2010/wordml')
    
    body = SubElement(document, w_tag('body'))
    
    # 标题
    add_para(body, '附件2：', bold=True)
    add_para(body, '2026年春假研学暨社会实践周报告', bold=True, center=True)
    add_empty_para(body)
    
    # 基本信息
    add_para(body, f'调研主题：{INFO["调研主题"]}')
    add_empty_para(body)
    
    form_str = '参与形式：☑ 个人   □ 团队' if INFO['参与形式'] == '个人' else '参与形式：□ 个人   ☑ 团队'
    add_para(body, form_str)
    add_empty_para(body)
    
    add_para(body, f'调研地点：{INFO["调研地点"]}')
    add_empty_para(body)
    
    add_para(body, f'调研时间：2026年{INFO["调研时间_开始"]}—{INFO["调研时间_结束"]}')
    add_empty_para(body)
    
    # 项目类别
    add_para(body, '项目类别：')
    for cat in CATEGORIES:
        checked = '☑' if INFO['项目类别'] == cat else '□'
        add_para(body, f'  {checked}{cat}调研实践')
    add_empty_para(body)
    
    # 基本信息表
    add_para(body, '基本信息表', bold=True)
    add_empty_para(body)
    
    info_items = [
        ('姓名', INFO['姓名']),
        ('学院', INFO['学院']),
        ('班级', INFO['班级']),
        ('手机', INFO['手机']),
        ('电子信箱', INFO['邮箱']),
        ('学号', INFO['学号']),
        ('指导教师姓名', INFO['指导教师姓名']),
        ('指导教师学院', INFO['指导教师学院']),
        ('联系方式', INFO['指导教师联系方式']),
        ('是否随团', INFO['是否随团']),
    ]
    for label, val in info_items:
        add_para(body, f'{label}：{val}')
    
    add_empty_para(body)
    
    # 调研报告正文
    add_para(body, '调研报告', bold=True, center=True)
    add_empty_para(body)
    
    for raw_line in REPORT_BODY.split('\n'):
        line = raw_line.rstrip()
        if line == '':
            add_empty_para(body)
        elif line[:2] in ('一、', '二、', '三、', '四、', '五、', '六、'):
            add_para(body, line, bold=True)
        else:
            add_para(body, line)
    
    add_empty_para(body)
    
    # 支撑材料
    add_para(body, '支撑材料', bold=True)
    add_para(body, '（实地照片不少于5张，含个人照片、地标场景、过程照，清晰可辨）')
    add_empty_para(body)
    add_para(body, '附：')
    add_para(body, '1. 本人在北大红楼正门的合影')
    add_para(body, '2. 红楼红砖外墙地标照片')
    add_para(body, '3. 参观"新文化运动陈列"的过程照片（共2张）')
    add_para(body, '4. 《新青年》编辑部旧址参观留影')
    
    add_empty_para(body)
    add_empty_para(body)
    
    # sectPr
    sectPr = SubElement(body, w_tag('sectPr'))
    pgSz = SubElement(sectPr, w_tag('pgSz'))
    pgSz.set(w_tag('w'), '11907')
    pgSz.set(w_tag('h'), '16839')
    pgMar = SubElement(sectPr, w_tag('pgMar'))
    pgMar.set(w_tag('top'), '1440')
    pgMar.set(w_tag('right'), '1440')
    pgMar.set(w_tag('bottom'), '1440')
    pgMar.set(w_tag('left'), '1440')
    
    return ET.tostring(document, encoding='UTF-8', xml_declaration=True)

def main():
    open(OUTPUT_LOG, 'w', encoding='utf-8').close()
    template = r'D:\报告\报告模板.docx'
    output = r'D:\报告\2026年春假研学实践报告_完成版.docx'
    
    log('开始生成报告（真实信息版）...')
    log(f'姓名: {INFO["姓名"]}')
    log(f'学号: {INFO["学号"]}')
    log(f'班级: {INFO["班级"]}')
    log(f'地点: {INFO["调研地点"]}')
    log(f'时间: 2026年{INFO["调研时间_开始"]}—{INFO["调研时间_结束"]}')
    
    if not os.path.exists(template):
        log(f'错误：模板文件不存在: {template}')
        return
    
    new_doc_xml = build_document()
    log(f'document.xml 生成完成，大小: {len(new_doc_xml)} 字节')
    
    with zipfile.ZipFile(template, 'r') as zin:
        with zipfile.ZipFile(output, 'w', zipfile.ZIP_DEFLATED) as zout:
            for item in zin.namelist():
                if item == 'word/document.xml':
                    continue
                data = zin.read(item)
                zout.writestr(item, data)
            zout.writestr('word/document.xml', new_doc_xml)
            log(f'写入新 document.xml ({len(new_doc_xml)} 字节)')
    
    fsize = os.path.getsize(output)
    log(f'✅ 报告已生成！文件大小: {fsize} 字节')
    log(f'路径: {output}')

if __name__ == '__main__':
    main()
