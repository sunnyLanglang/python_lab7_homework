import requests
import json

def get_rickandmorty_character(character_id):
    """获取并打印指定ID的瑞克和莫蒂角色信息"""
    
    # 1. 构建请求URL（这里以获取单个角色为例）
    url = f"https://rickandmortyapi.com/api/character/{character_id}"
    
    try:
        # 2. 发送GET请求
        response = requests.get(url)
        response.raise_for_status()  # 检查请求是否成功
        
        # 3. 解析JSON响应
        character_data = response.json()
        
        # 4. 提取需要的信息（这里提取了7个字段，你可以根据需要调整）
        char_id = character_data['id']
        name = character_data['name']
        status = character_data['status']
        species = character_data['species']
        gender = character_data['gender']
        origin = character_data['origin']['name']
        location = character_data['location']['name']
        # 可选：image = character_data['image']  # 角色图片URL
        
        # 5. 结构化输出
        print("=" * 50)
        print(f"          角色信息 (ID: {char_id})")
        print("=" * 50)
        print(f"姓名 (Name)      : {name}")
        print(f"状态 (Status)    : {status}")
        print(f"物种 (Species)   : {species}")
        print(f"性别 (Gender)    : {gender}")
        print(f"出身地 (Origin)  : {origin}")
        print(f"最后位置 (Location): {location}")
        print("-" * 50)
        
    except requests.exceptions.HTTPError as http_err:
        if response.status_code == 404:
            print(f"错误：找不到 ID 为 {character_id} 的角色。")
        else:
            print(f"HTTP 错误: {http_err}")
    except Exception as err:
        print(f"发生错误: {err}")

# 主程序：获取ID为1的角色（瑞克）
if __name__ == "__main__":
    get_rickandmorty_character(826)
    
    # 你也可以试试其他角色，比如莫蒂（ID=2）
    # get_rickandmorty_character(2)