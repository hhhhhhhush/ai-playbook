#!/usr/bin/env python3
"""第 5 章 5.2 算例：DeepSeek V4-Pro 峰时价（2026-12-30 查官方文档）。

峰时：未命中 9 元/百万 token；输出 27 元/百万；缓存命中 0.30 元/百万。
官方说明：谷时价格为峰时的一半。
"""
PEAK_IN, PEAK_OUT, PEAK_HIT = 9.0 / 1e6, 27.0 / 1e6, 0.30 / 1e6


def cost(inp, out, hit=0):
    miss = max(0, inp - hit)
    return round(miss * PEAK_IN + hit * PEAK_HIT + out * PEAK_OUT, 4)


# A. 30 轮：每轮问 200，答 400，系统 800
rounds = []
for n in range(1, 31):
    inp = 800 + 600 * (n - 1) + 200
    rounds.append((n, inp, cost(inp, 400)))
total30 = round(sum(r[2] for r in rounds), 4)
fresh = round(30 * cost(1000, 400), 4)
sum_in = sum(r[1] for r in rounds)
repeat_cost = round(sum((r[1] - 1000) * PEAK_IN for r in rounds) / total30 * 100, 1)
repeat_in = round((sum_in - 30 * 1000) / sum_in * 100, 1)

print('A 30轮 总=%.4f 首=%.4f 末=%.4f 倍数=%.1f 新会话=%.4f 比值=%.2f 输入合计=%d 重复占比(成本)=%.1f%% 重复占比(输入)=%.1f%%'
      % (total30, rounds[0][2], rounds[-1][1] and rounds[-1][2], rounds[-1][2] / rounds[0][2],
         fresh, total30 / fresh, sum_in, repeat_cost, repeat_in))
print('  A 第10轮 %.4f 第20轮 %.4f' % (rounds[9][2], rounds[19][2]))

# B. 固定系统提示词 2,000 token 跑 1,000 次（只算输入）
b_no = round(2000 * PEAK_IN * 1000, 2)
b_yes = round(2000 * PEAK_HIT * 1000, 2)
print('B %.2f -> %.2f 省 %.1f%%' % (b_no, b_yes, (1 - b_yes / b_no) * 100))

# C. 1,000 条分类：270 正文 + 300 提示，输出 30
c_full = round((570 * PEAK_IN + 30 * PEAK_OUT) * 1000, 4)
c_hit = round((270 * PEAK_IN + 300 * PEAK_HIT + 30 * PEAK_OUT) * 1000, 4)
c_small = round((270 * 0.5 + 300 * 0.5 + 30 * 2.0) / 1e6 * 1000, 4)
print('C full=%.4f hit=%.4f small=%.4f 省%%=%d 小模型倍数=%.1f'
      % (c_full, c_hit, c_small, round((1 - c_hit / c_full) * 100), c_full / c_small))

# D. 上下文压缩 10 万 -> 1 万，输出 500
print('D %.4f -> %.4f 省 %.1f%%' % (cost(100000, 500), cost(10000, 500),
                                   (1 - cost(10000, 500) / cost(100000, 500)) * 100))
