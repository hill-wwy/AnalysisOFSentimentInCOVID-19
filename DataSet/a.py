def calculate_stats(data):
    # 问题1：未处理空列表输入（可能导致除零错误）
    mean = sum(data) / len(data)
    
    # 问题2：低效的方差计算（未使用公式优化）
    var = 0
    for x in data:
        var += (x - mean)**2
    var /= len(data)
    
    # 问题3：未保留中间计算结果
    print(f"临时均值: {mean}")
    
    # 问题4：魔法数字（应定义为常量）
    if var > 100:
        print("方差过大")
    
    # 问题5：返回类型不一致（可能返回元组或None）
    return mean, var

# 问题6：未验证输入数据类型
data = [1, 2, '3', 4]  # 包含字符串的列表
result = calculate_stats(data)

# 问题7：未处理可能的异常
print(f"结果: {result}")

# 问题8：重复定义（函数功能重叠）
def get_average(values):
    return sum(values)/len(values)

# 问题9：未使用的导入
import math