def bmi():
    print("=== BMI 計算機 ===")
    
    try:
        height = float(input("請輸入身高:"))
        weight = float(input("請輸入體重:"))

        if height <= 0 or weight <= 0:
            print("錯誤：身高與體重必須大於 0")
            return

        bmi = weight / (height ** 2)

        print(f"\n您的 BMI 數值為：{bmi:.2f}")

        if bmi < 18.5:
            category = "過輕"
        elif 18.5 <= bmi < 24:
            category = "正常"
        elif 24 <= bmi < 27:
            category = "過重"
        else:
            category = "肥胖"

        print(f"健康狀態評估：{category}")

    except ValueError:
        print("錯誤：請輸入正確的數字格式！")
    bmi()