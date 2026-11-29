
import random

# 随机生成一个 1 到 100 的数字
secret_number = random.randint(1, 100)
attempts = 0

print("========================")
print("      猜数字挑战游戏")
print("========================")
print("我已经想好了一个数字（1~100）")
print("你来猜猜看！")

while True:
    guess_text = input("\n请输入数字：")

    try:
        guess = int(guess_text)
    except ValueError:
        print("请输入正确的整数哦！")
        continue

    if guess < 1 or guess > 100:
        print("请输入 1 到 100 之间的数字！")
        continue

    attempts += 1

    if guess > secret_number:
        print("太大了！")
    elif guess < secret_number:
        print("太小了！")
    else:
        print(f"恭喜你，猜对了！")
        print(f"你一共猜了 {attempts} 次！")
        break
