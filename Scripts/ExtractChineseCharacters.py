import json
import os
import re

#要提取文字的json文件所在的根目录
jsonRootFolder=""
# 输出提取字符集的路径，例如D:\字库.txt
output_file =  ""  


base_characters="奇立便雅f擎坚探照锡李欧腾窸体涡伙飙害问双杠现嚼丝度月药低快战g窗鲭最瓷Y活”北言&丘械圆7^？髓主以扭挑“破望枪券猪支刻录受了两洲买M者矩帮粘圈防喂N偶闪桔钮旋虽男森旅消霸供铺办火打再画乎树时交原罐钟款治如南学异从樱诞资属邪彩场婚t据 泼庭站村令z段雨-苔弃屉倒灭亿S演驰颜海l地各除黄睡谜规竖结靴欣拉引努辆蹈犬差认5I派4几女领农花牛鲁用幸氏管十堂维龄鱼离盆恋幻尝怖伏动汇啦奥＋茫礼第示萝;于熟亚险波右里洛简陆作号生浆常宫闭辨经笔听触有辛厚虞爸份钳孩巴音6接基拒被堇赢七周排叭尾复剥象旧恩[顺篮什冬帕苍怎板怀鲑射刚坡藓欢掷鱵面套暂挂留仰暴哨祝事工a拼可屏冻系且依距章昆y_}流永预置罗方列伊意鲷抓个栅热想仑蒙师仿候蕾卫鳕箭续至退梭叠按涂做,痨求嘛器谓免T鲪哭蓬全喇娘痛枕育饰指英丑职控皱V享定旗赠恭果能欲乌鲀科值随鳉命藏凳绪帽$P榜变抱明福收蝠刷概物胡级晓模兑'相朱遇]舞宇谢足储勇途繁k抚骄查增油贼评肺翻博么整虎决驱拍{束赤心邓日今玩靠剪C沙泻由满专设掌二览丁精鲫好陷大鲱蓝络赋赏绘憬A缀鲯爱参榄看云继选库投产。待兹鲨数憾手希止蜜卖L左D幽队蝴窣造难根纪猫冲蟹横零击玛砖渐硬扫献口避人金念眉需都越深比每厘量士门侵鳝h颈调脉镇rd疮坠肯疲错逝断推田点姜抢针兴雄麝吗同髻守因积郁富骷鸦获堆子你漂行局Z庆骋X算共苦具晶忙G坏效碗佛:%c盒★驶橡泡司元孔泥鲶缇临K诉秋蛋饵亮植啡绅炸狂务气架疗颌和性碎电泰悬橙鲻状秘记撞保勿玉传须康然仓假借话优菇寸厉刀片胆薰R够西剧军禁阶绝养疯灾8斑迄小术林掉来仙当塘锐聚走迪真平魅揭舌无荚提宅美董余迎糕遥把酬久绣账洁鲢氛衣炮君布瑰街域病自佣杰昏拥贵一择群功J存牧梯Q噗独枚菜哥 族御鲟合U，莱咖柜信跳住谈鲼率髅图皇阿鳖摒找拿首阳印换魟盖订瓦：混顾）特趣鹤竿送泉鳟近浓弄程础导类志才呢漆八寂疑安服招鬼修抬珠负委甘勒棘藻密新雇会绩锯3边味我忆料头路H中莲序执姿帝亲并析向鲦梵羽赛件释微尖未研逐荣o脑摸您添驾绿圾纳 克佐她放山腔练游将进竹p报羞商坦白马起燃木户乐龟情羊娜底B目身要湖该技直鞠#遗使糟抛0嘞冰棕s岛餐馆吧车　觉(竞配\"雷加牌到洋条灯键任傲册焰w敛粉鸡耗详义鉴胜攒豚伞对蝌钩九愿态沧/铝臂麻视还牙甜爆薇典劳四弯蜗标店杂很蹦梦槽区冗锋9鰤梗怪<贝鼓尺兰们持别计奋紫熊曲浴剑分霍思逆诠—喝城瓢狗轿~桧戏题琉后力箱瘾笼证眼掘项煎玫锤鳅追宴宠解雀菊伤桌百在光虾高脱助限吸刺恼贪既寻侧遮弧×赶理千1璃远=业其观的展球笛挖迈切骨询裂胎蝶毛团币烁叫顶卡穆弹甩胃烧漠铁翁块鼻e先爵多却聊炉单 像代狭酷银之耐鲉帅凤秀轻母危紧弱剩蛙愧血座绕冠邀船步缘茨鳗宝风回姐土*尽落只祭公尘品夺激轮糖甲巧误上瓜寿弟鳃皮纵猛万僵迷征成浪房缓卉神厅伴昂医红所憧瞌案缩镀验烈票叶！更、费香武些怒说此倾蓄取阻入召处贺尔杜通虹吉凯凭售奖柱良财. 测勤水唯己噩完样锅初承显机盘普星运抽迹@b购失长蚪院停苞外j哪沸鲈俱矮略实楼节朵镜m跃斗鲆露式股货稀层那请2与遍垃殊正石般龙种青握责河F究必见纹内鹿松极川软三秒装重为词着创似莫适液妆脸惊升试关超他虫穿励况界茶得食乡奶应棒习形>耀榈感夜框菀攻卷型桶渊`斯带拜铅托鲸去课倍价集线野乏鰆锦递备细护跑息告鳄响抗鲤市鲔劲终椅兄+谷空喜稍返固筋伸柔壳发校脚台争利准棱居转n兼黑宙咨世瞬尸折葵始语环幕厨·天唤格!势梅鹰就灵烦塔雪少付崎航)何色扮过蒂材蘑柴啊哦而包摇斩员充蔷即浮字法 趁年写国速袋败达丽夏约粗这墙尼开替搪狮（?历草痂侘鱛前累挥给x轨逃嗯赫又也鲎・…池移总疾下杯喊锁钱源莽次兔i识童影吃则忧鸟是艺等连滑耳强姆某岩启出易绵但u霜王张夫碰太 名祥晚间检网募戴素客沫操清©惫衡期确不丢彻岖书闻米干培呼室柳鲣教 家鼠缠珍扩道非呐古位知歉飞蓑芳恐摆没广压注W壶衅本扬喷表德往～肩EO圣改东杏减钓制忽胞漫孟莉q化园角或让橄巨稳父索已致部声覆额尚v摄困考佳卢"

def contains_japanese(text):
    # 定义日语字符的正则表达式范围
    japanese_pattern = re.compile(
        #r'[\u3040-\u309F\u30A0-\u30FF\u4E00-\u9FAF\u3000-\u303F]'
        r'[\u3040-\u309F\u30A0-\u30FF\u3000-\u303F]'
    )
    # 搜索字符串中是否包含日语字符
    return bool(japanese_pattern.search(text))


# 提取所有字符
all_characters = []

for root, dirs, files in os.walk(jsonRootFolder):
    for file in files:
        if file.endswith('.json'):  # 检查文件是否是JSON文件
            allsource_label=set()
            jsonPathTemp=os.path.join(root, file)
            # 读取JSON文件
            with open(jsonPathTemp, 'r', encoding='utf-8') as jsonfile:
                data = json.load(jsonfile)
                # 遍历JSON数据
                for key, value in data.items():
                    if value.get("source_label") is not None:
                        source_label = value.get("source_label")
                        secondary_source_label = value.get("secondary_source_label")
                        if file == "sound.json" or file == "celebrate.json" or file == "birthday.json":
                            if value.get("message") is not None:
                                all_characters.extend(list(value.get("message")))
                        if file == "mgCar.json":
                            if key[0:11] == "stage_stage":
                                 if value.get("message") is not None:
                                        all_characters.extend(list(value.get("message")))
                            elif secondary_source_label != "nil": #and secondary_source_label != "0":
                                if value.get("message") is not None:
                                    all_characters.extend(list(value.get("message")))
                        if file == "mgZmb.json":
                            if key[0:12] == "skill_weapon":
                                 if value.get("message") is not None:
                                        all_characters.extend(list(value.get("message")))
                            elif key[0:9] == "cell_name":
                                 if value.get("message") is not None:
                                        all_characters.extend(list(value.get("message")))
                            elif key[0:16] == "stage_medal_info":
                                 if value.get("message") is not None:
                                        all_characters.extend(list(value.get("message")))
                            elif key[0:7] == "weapon_":
                                 if value.get("message") is not None:
                                        all_characters.extend(list(value.get("message")))
                            elif key[0:7] == "zombie_":
                                 if value.get("message") is not None:
                                        all_characters.extend(list(value.get("message")))
                            elif secondary_source_label != "nil": #and secondary_source_label != "0":
                                if value.get("message") is not None:
                                    all_characters.extend(list(value.get("message")))
                        if file == "mgBtl.json":
                            if key[0:10] == "Btl_accept":
                                if value.get("message") is not None:
                                        all_characters.extend(list(value.get("message")))
                            if key[0:9] == "Btl_telop":
                                if value.get("message") is not None:
                                        all_characters.extend(list(value.get("message")))
                            elif secondary_source_label != "nil": #and secondary_source_label != "0":
                                if value.get("message") is not None:
                                    all_characters.extend(list(value.get("message")))
                        if file == "mgFsh.json":
                            if key[0:12] == "fsh_fishname":
                                if value.get("message") is not None:
                                        all_characters.extend(list(value.get("message")))
                            elif key[0:10] == "fsh_tackle":
                                if value.get("message") is not None:
                                        all_characters.extend(list(value.get("message")))
                            elif secondary_source_label != "nil": #and secondary_source_label != "0":
                                if value.get("message") is not None:
                                    all_characters.extend(list(value.get("message")))
                        if file == "mgChf.json":
                            if key[0:12] == "chf_DishName":
                                if value.get("message") is not None:
                                        all_characters.extend(list(value.get("message")))
                            elif key[0:9] == "chf_News_":
                                if value.get("message") is not None:
                                        all_characters.extend(list(value.get("message")))
                            elif secondary_source_label != "nil": #and secondary_source_label != "0":
                                if value.get("message") is not None:
                                    all_characters.extend(list(value.get("message")))
                        if file == "mgExp.json":
                            if source_label[0:14] != "mgExp_game_mes" and source_label[0:14] != "mgExp_game_sys" and source_label[0:17] != "mgExp_diary_creem":
                                if value.get("message") is not None:
                                        all_characters.extend(list(value.get("message")))
                            elif secondary_source_label != "nil": #and secondary_source_label != "0":
                                if value.get("message") is not None:
                                    all_characters.extend(list(value.get("message")))
                        if file == "gate.json":
                            if source_label == "nil":
                                if value.get("message") is not None:
                                        all_characters.extend(list(value.get("message")))
                            elif secondary_source_label != "nil": #and secondary_source_label != "0":
                                if value.get("message") is not None:
                                    all_characters.extend(list(value.get("message")))
                        
                        # if file == "mgSht.json":
                        #     if source_label != "mgSht_white_small" and source_label != "mgSht_copyright" \
                        #        and source_label != "mgSht_message" :
                        #         if secondary_source_label != "nil" and secondary_source_label != "0":
                        #             if value.get("message") is not None:
                        #                 all_characters.extend(list(value.get("message")))
                        # if file == "mgTrd.json":
                        #     if secondary_source_label != "nil" and secondary_source_label != "0":
                        #         if value.get("message") is not None:
                        #             all_characters.extend(list(value.get("message")))
                        # if file == "mgZmb.json":
                        #     if secondary_source_label != "nil" and secondary_source_label != "0":
                        #         if value.get("message") is not None:
                        #             all_characters.extend(list(value.get("message")))
                        else:
                            if secondary_source_label != "nil":# and secondary_source_label != "0":
                                if value.get("message") is not None:
                                    all_characters.extend(list(value.get("message")))

all_characters.extend(list("1234567890qwertyuiopasdfghjklzxcvbnmQWERTYUIOPASDFGHJKLMNBVCXZ/,."))
all_characters.extend(list("称"))

# 去重
unique_characters = set(all_characters)
allcharacterstr=''.join(unique_characters)
allcharacterstr=allcharacterstr.replace('\n', '').replace('\r', '')

# #进一步去除已有的字符
allcharacterstr = set(allcharacterstr)-set(base_characters)

unique_characters=list(allcharacterstr)
# 打印结果
print("提取的所有字符（去重后）：")
print(''.join(unique_characters))


with open(output_file, 'w', encoding='utf-8') as outfile:
    new_line = []  # 存储处理后的字符
    for char in unique_characters:  # 逐字符处理
        if char == ' ':  # 如果是空格，直接添加到结果中
            new_line.append("   ")
        # 将字符和其Unicode码拼接
        else:
            new_line.append(f"&#x{ord(char):04X}; ")
    # 将处理后的行写入输出文件
    outfile.write(''.join(new_line) + '\n')
print("总字数：", len(unique_characters))