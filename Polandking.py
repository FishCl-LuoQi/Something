# 写个字典，根据输入的时间判断国王名字
# 去世年份默认是当前王朝，次年是下一王朝
import bisect   # 用二分法

dynasty_point = [1138, 1295, 1300, 1399, 1572, 1864]
dynasty = ['无国王时期', '皮雅斯特王朝', '普热米斯尔王朝', '安茹-西西里王朝', '雅盖隆王朝', '待定', '无国王时期']


year = int(input('输入当前年份：'))

def check(year):
    idx = bisect.bisect(dynasty_point, year)
    return dynasty[idx]

name = check(year)
print(f'此时是{name}！')
    