# 修改后的 taobao_crawler.py
import requests
import hashlib
import time
import json
import re
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from datetime import datetime

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'SimSun']
plt.rcParams['axes.unicode_minus'] = False

# 从cookie中提取token
cookie_str = 'bxuab=0; cookie2=1b12b62305d76275f356b813b791876b; t=b1a96dad598607995a220561b43c7fc9; _tb_token_=f3eba5b15eebe; thw=xx; wk_cookie2=15b92f4172e38a0b23dece9aacd9b5c1; wk_unb=UUpgQhd3hHWSMeUFUQ%3D%3D; cnaui=2214776781002; aui=2214776781002; arms_uid=7901328e-7217-4a37-b2cf-b9c3253374ca; 3PcFlag=1762848222532; cna=bh9+ISbTuksBASQJiVofyHD1; lgc=tb311854464711; cancelledSubSites=empty; dnk=tb311854464711; tracknick=tb311854464711; sn=; _hvn_lgc_=0; havana_lgc2_0=eyJoaWQiOjIyMTQ3NzY3ODEwMDIsInNnIjoiZmFhMTU1OGIwNWM4YzI3ZTZiMjg4ZjlkNjU4MjZlZmMiLCJzaXRlIjowLCJ0b2tlbiI6IjFNc0dMTTVCTkk4M1dtN3ozUkRWeXRnIn0; xlly_s=1; unb=2214776781002; uc1=existShop=false&cookie14=UoYY4H0owaG6Zw%3D%3D&cookie16=URm48syIJ1yk0MX2J7mAAEhTuw%3D%3D&pas=0&cookie21=UIHiLt3xTIkz&cookie15=V32FPkk%2Fw0dUvg%3D%3D; uc3=id2=UUpgQhd3hHWSMeUFUQ%3D%3D&nk2=F5RGNwnLjSpm0M2ti4o%3D&vt3=F8dD2klvKPgRtrP9ppc%3D&lg2=URm48syIIVrSKA%3D%3D; csg=6e9d6a4a; cookie17=UUpgQhd3hHWSMeUFUQ%3D%3D; skt=19edbb223f227da9; existShop=MTc2MzQ2NjI5NA%3D%3D; uc4=id4=0%40U2gqzccAuhk3SJ1VXjC42rjokLoviHR1&nk4=0%40FY4NAq0GALYoyOehbgQB%2BqSMVdKzK0LicA%3D%3D; _cc_=U%2BGCWk%2F7og%3D%3D; _l_g_=Ug%3D%3D; sg=122; _nk_=tb311854464711; cookie1=AClgTGgNb1XW7bmEAYff2l0Uii%2F2AORgiv5784uzJQk%3D; sgcookie=E100lU2s6tT3cWkQTyszkX79jzI0zGmEb%2B9SL7nSKDRhA8uc9Z%2BJ6TmwjVKecHuvVgeLpUf%2Fcm5C%2BpYja2LFbCtNsWtUQMbS7m3qN1Abi7UEvJk%3D; mtop_partitioned_detect=1; _m_h5_tk=3ca67b73fa553a47353e49fa9d84172d_1763624942682; _m_h5_tk_enc=34cd2b0cb8ac8e07e6f4fa3afdaaa593; _samesite_flag_=true; havana_lgc_exp=1794721111043; sdkSilent=1763645911043; havana_sdkSilent=1763645911043; tfstk=gp3m2FOy4mrjt4QfmC4Xm3iWXF-Rhra_sAQTBPew48y5HtQx_5ziUAdbHfJjIV2rO-BYuGHu_AD4Hodbufyi_vqY3nM9SVDtEIMi1INaQAkgBmKJJjGb5PJLIeLKGxyozuog0ily_SNewS8IFVYL5PJpegQace4snhcUfRSza8Ng_trqQzlzGS4a_SzwZ8PgOGWqQPRkZ5FV0tza3zyzGWaaQAzwZby7sPPqQPRoa8NZBw5zHAkjzdTdIyHo-OuTio2Eg-cxg4R0qiG0EwQKrYr0LKel7NuuifPpYBbHXJoQHkeIUUQ0SbPiEknDKZDi_XiaqVX2MvlZh44b-hdbx0o-vomk3N2-k5qU7ufN7b4uFv088eWuN0lxbqMcsNPjk2EgduAN5lUrJkoEn1OIarPZCkg9dZwq_XgIvyYcdSmrtzjzZgSEwi__aC3PfGZ4N72LHkOmKf3NMuAkZMoQ07N2JQAlfGZ4N72pZQjedoP7geC..; isg=BNPTAa_qvuS7HnPZRFCkGHasYlf9iGdKtiH97IXyLvIpBPKmD1hJmmUeP3Rqkr9C'

# 使用正则表达式提取 _m_h5_tk
match = re.search(r'_m_h5_tk=([^_]+)_', cookie_str)
if match:
    token = match.group(1)
else:
    token = 'b4ca97743681a7774c418510bc05e8c9'

print(f"使用的token: {token}")


def save_to_json(data, filename):
    """将数据保存为JSON文件"""
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"数据已保存到: {filename}")
        return True
    except Exception as e:
        print(f"保存文件失败: {e}")
        return False


def save_to_csv(data, filename):
    """将数据保存为CSV文件"""
    try:
        df = pd.DataFrame(data)
        df.to_csv(filename, index=False, encoding='utf-8-sig')
        print(f"数据已保存到: {filename}")
        return True
    except Exception as e:
        print(f"保存CSV文件失败: {e}")
        return False


def analyze_taobao_data(items_data, search_keyword):
    """分析淘宝数据并生成可视化图表"""
    print("\n" + "="*60)
    print("开始数据分析与可视化...")
    print("="*60)
    
    # 创建分析结果目录
    analysis_dir = f"./taobao_analysis_{search_keyword}"
    os.makedirs(analysis_dir, exist_ok=True)
    
    # 转换为DataFrame
    df = pd.DataFrame(items_data)
    
    # 数据清洗和转换
    # 提取价格数值（去除符号和文本）
    df['价格数值'] = df['价格'].astype(str).str.replace('¥', '').str.replace('￥', '').str.replace(',', '').astype(float)
    
    # 提取销量数值
    df['销量数值'] = df['销量'].astype(str).str.extract('(\d+)').fillna(0).astype(int)
    
    print(f"\n📊 数据概览:")
    print(f"总商品数: {len(df)}")
    print(f"价格范围: ¥{df['价格数值'].min():.2f} - ¥{df['价格数值'].max():.2f}")
    print(f"平均价格: ¥{df['价格数值'].mean():.2f}")
    
    # 1. 价格分布分析 - 缩小图表尺寸
    plt.figure(figsize=(10, 6))
    
    plt.subplot(2, 2, 1)
    plt.hist(df['价格数值'], bins=20, alpha=0.7, color='skyblue', edgecolor='black')
    plt.title(f'{search_keyword}价格分布', fontsize=12, fontweight='bold')
    plt.xlabel('价格（元）')
    plt.ylabel('商品数量')
    plt.grid(alpha=0.3)
    
    # 2. 销量TOP10商品
    plt.subplot(2, 2, 2)
    top_sales = df.nlargest(10, '销量数值')
    plt.barh(range(len(top_sales)), top_sales['销量数值'], color='lightcoral')
    plt.yticks(range(len(top_sales)), [title[:15] + '...' if len(title) > 15 else title for title in top_sales['标题']])
    plt.title('销量TOP10商品', fontsize=12, fontweight='bold')
    plt.xlabel('销量')
    
    # 3. 地区分布
    plt.subplot(2, 2, 3)
    region_counts = df['省份'].value_counts().head(8)
    plt.pie(region_counts.values, labels=region_counts.index, autopct='%1.1f%%', startangle=90)
    plt.title('商品地区分布TOP8', fontsize=12, fontweight='bold')
    
    # 4. 价格-销量散点图
    plt.subplot(2, 2, 4)
    plt.scatter(df['价格数值'], df['销量数值'], alpha=0.6, color='green')
    plt.title('价格-销量关系', fontsize=12, fontweight='bold')
    plt.xlabel('价格（元）')
    plt.ylabel('销量')
    plt.grid(alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(f'{analysis_dir}/基础分析图表_{search_keyword}.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 5. 店铺销售统计 - 缩小图表尺寸
    plt.figure(figsize=(12, 6))
    
    # 按店铺统计
    shop_stats = df.groupby('店铺').agg({
        '价格数值': ['count', 'mean', 'sum'],
        '销量数值': 'sum'
    }).round(2)
    
    shop_stats.columns = ['商品数量', '平均价格', '总销售额', '总销量']
    shop_stats = shop_stats.nlargest(15, '商品数量')
    
    # 店铺商品数量柱状图
    plt.subplot(1, 2, 1)
    plt.barh(range(len(shop_stats)), shop_stats['商品数量'], color='lightblue')
    plt.yticks(range(len(shop_stats)), shop_stats.index, fontsize=8)
    plt.title('店铺商品数量TOP15', fontsize=12, fontweight='bold')
    plt.xlabel('商品数量')
    
    # 店铺平均价格
    plt.subplot(1, 2, 2)
    plt.barh(range(len(shop_stats)), shop_stats['平均价格'], color='lightgreen')
    plt.yticks(range(len(shop_stats)), shop_stats.index, fontsize=8)
    plt.title('店铺平均价格TOP15', fontsize=12, fontweight='bold')
    plt.xlabel('平均价格（元）')
    
    plt.tight_layout()
    plt.savefig(f'{analysis_dir}/店铺分析_{search_keyword}.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 6. 地区-价格热力图 - 缩小图表尺寸
    plt.figure(figsize=(10, 6))
    
    # 创建地区-价格透视表
    region_price_pivot = df.pivot_table(
        values='价格数值',
        index='省份',
        columns=pd.cut(df['价格数值'], bins=5),
        aggfunc='count',
        fill_value=0
    )
    
    sns.heatmap(region_price_pivot, annot=True, fmt='d', cmap='YlOrRd')
    plt.title('地区-价格分布热力图', fontsize=14, fontweight='bold')
    plt.xlabel('价格区间')
    plt.ylabel('地区')
    plt.tight_layout()
    plt.savefig(f'{analysis_dir}/地区价格热力图_{search_keyword}.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 生成统计报告
    generate_statistical_report(df, search_keyword, analysis_dir)
    
    return df


def generate_statistical_report(df, search_keyword, analysis_dir):
    """生成统计分析报告"""
    print("\n" + "="*60)
    print("生成统计分析报告...")
    print("="*60)
    
    report_content = []
    report_content.append(f"淘宝{search_keyword}数据分析报告")
    report_content.append("="*50)
    report_content.append(f"生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report_content.append(f"分析商品数量: {len(df)}")
    report_content.append("")
    
    # 基本统计
    report_content.append("📈 基本统计信息:")
    report_content.append(f"  价格统计:")
    report_content.append(f"    - 最高价格: ¥{df['价格数值'].max():.2f}")
    report_content.append(f"    - 最低价格: ¥{df['价格数值'].min():.2f}")
    report_content.append(f"    - 平均价格: ¥{df['价格数值'].mean():.2f}")
    report_content.append(f"    - 价格中位数: ¥{df['价格数值'].median():.2f}")
    report_content.append("")
    
    # 销量统计
    report_content.append("📊 销量统计:")
    report_content.append(f"  总销量: {df['销量数值'].sum()} 件")
    report_content.append(f"  平均销量: {df['销量数值'].mean():.1f} 件")
    report_content.append(f"  最高销量: {df['销量数值'].max()} 件")
    report_content.append("")
    
    # 地区分析
    report_content.append("🏙️ 地区分布TOP5:")
    region_stats = df['省份'].value_counts().head()
    for region, count in region_stats.items():
        percentage = (count / len(df)) * 100
        report_content.append(f"  {region}: {count} 件 ({percentage:.1f}%)")
    report_content.append("")
    
    # 店铺分析
    report_content.append("🏪 店铺分析TOP5:")
    shop_stats = df['店铺'].value_counts().head()
    for shop, count in shop_stats.items():
        percentage = (count / len(df)) * 100
        report_content.append(f"  {shop}: {count} 件 ({percentage:.1f}%)")
    report_content.append("")
    
    # 价格区间分析
    report_content.append("💰 价格区间分布:")
    price_bins = [0, 100, 500, 1000, 5000, float('inf')]
    price_labels = ['0-100', '100-500', '500-1000', '1000-5000', '5000+']
    df['价格区间'] = pd.cut(df['价格数值'], bins=price_bins, labels=price_labels)
    price_interval_stats = df['价格区间'].value_counts().sort_index()
    for interval, count in price_interval_stats.items():
        percentage = (count / len(df)) * 100
        report_content.append(f"  {interval}元: {count} 件 ({percentage:.1f}%)")
    
    # 保存报告
    report_filename = f"{analysis_dir}/数据分析报告_{search_keyword}.txt"
    with open(report_filename, 'w', encoding='utf-8') as f:
        f.write('\n'.join(report_content))
    
    print(f"✅ 分析报告已保存: {report_filename}")
    
    # 打印报告摘要
    print("\n" + "="*50)
    print("数据分析报告摘要")
    print("="*50)
    for line in report_content[:15]:  # 只打印前15行作为摘要
        print(line)


def get_taobao_search_data(keyword="红米手机", page=1):
    """获取淘宝搜索数据"""

    # 更新时间戳
    u = int(time.time() * 1000)

    # 搜索参数 - 使用更简单的参数
    n_params = {
        "q": keyword,
        "search": "",
        "tab": "all",
        "style": "list",
        "page": page,
        "pageSize": 48,
        "sort": "_coefp"
    }

    data = {
        "appId": "43356",
        "params": json.dumps(n_params, separators=(',', ':'))
    }

    n_data = json.dumps(data, separators=(',', ':'))

    # 生成签名
    str_to_sign = token + "&" + str(u) + "&" + '12574478' + "&" + n_data
    sign = hashlib.md5(str_to_sign.encode('utf-8')).hexdigest()
    print("Sign:", sign)

    headers = {
        'cookie': cookie_str,
        'referer': 'https://uland.taobao.com/',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36 Edg/131.0.0.0',
        'accept': 'application/json',
        'accept-language': 'zh-CN,zh;q=0.9,en;q=0.8',
        'sec-ch-ua': '"Chromium";v="131", "Not_A Brand";v="24"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-site',
    }

    # 尝试不同的API端点
    api_endpoints = [
        'https://h5api.m.taobao.com/h5/mtop.relationrecommend.wirelessrecommend.recommend/2.0/',
        'https://h5api.m.taobao.com/h5/mtop.taobao.wsearch.getsearchitem/1.0/',
        'https://h5api.m.taobao.com/h5/mtop.taobao.detail.getdetail/6.0/'
    ]

    params = {
        'jsv': '2.7.2',
        'appKey': '12574478',
        't': u,
        'sign': sign,
        'api': 'mtop.relationrecommend.wirelessrecommend.recommend',
        'v': '2.0',
        'type': 'jsonp',
        'dataType': 'jsonp',
        'callback': 'mtopjsonp4',
        'data': n_data,
    }

    try:
        response = requests.get(url=api_endpoints[0], params=params, headers=headers, timeout=10)
        text = response.text
        print("原始响应:", text[:500])  # 打印前500个字符查看响应

        # 检查响应是否包含错误信息
        if "FAIL_SYS_TOKEN_EXOIRED" in text or "令牌过期" in text:
            print("令牌已过期，请更新cookie！")
            return None

        # 解析数据 - 使用更安全的解析方式
        if 'mtopjsonp4(' in text:
            # 修复正则表达式警告
            text_data = re.findall(r'mtopjsonp4\((.*)\)', text)
            if text_data:
                json_str = text_data[0]
                json_data = json.loads(json_str)

                # 检查API返回状态
                ret_info = json_data.get('ret', [])
                if ret_info and 'FAIL' in str(ret_info[0]):
                    print(f"API调用失败: {ret_info}")
                    return None

                # 安全地提取数据
                data_content = json_data.get('data', {})

                # 尝试不同的数据键名
                items_key = None
                for key in ['itemsArray', 'result', 'items', 'listItem']:
                    if key in data_content:
                        items_key = key
                        break

                if items_key:
                    itemsArray = data_content[items_key]
                    return itemsArray
                else:
                    print("未找到商品数据，可用键:", data_content.keys())
                    return None
            else:
                print("JSON数据解析失败")
                return None
        else:
            print("响应格式不符合预期")
            return None

    except Exception as e:
        print(f"请求失败: {e}")
        return None


def parse_item_info(item):
    """解析商品信息"""
    try:
        # 安全地提取信息
        title = item.get('title', '')
        # 清理标题中的HTML标签
        if title:
            title = re.sub(r'<[^>]+>', '', title)

        shop_info = item.get('shopInfo', {})
        shop_name = shop_info.get('title', '未知店铺')

        price = item.get('price', item.get('priceWap', '未知价格'))

        # 处理地区信息
        area = item.get('procity', item.get('location', ''))
        if area:
            area_info = area.split(' ')
            if len(area_info) == 1:
                province = area_info[0]
                city = '未知城市'
            else:
                province = area_info[0]
                city = area_info[1]
        else:
            province = '未知省份'
            city = '未知城市'

        sales = item.get('realSales', item.get('sold', 0))

        return {
            '标题': title,
            '店铺': shop_name,
            '价格': price,
            '省份': province,
            '城市': city,
            '销量': sales,
        }
    except Exception as e:
        print(f"解析商品信息失败: {e}")
        return None


# 主程序
if __name__ == "__main__":
    # 获取用户输入
    search_keyword = input("请输入你要搜索的商品关键词 (默认: 手机): ").strip()
    if not search_keyword:
        search_keyword = "手机"
    
    try:
        display_count = int(input("请输入你要显示的商品数量 (默认: 10): ") or "10")
    except ValueError:
        display_count = 10
    
    # 询问是否进行数据分析
    enable_analysis = input("是否进行数据分析和可视化? (y/n, 默认: y): ").strip().lower()
    if enable_analysis == '':
        enable_analysis = 'y'

    print(f"开始爬取淘宝数据: {search_keyword}")

    itemsArray = get_taobao_search_data(search_keyword, 1)

    if itemsArray:
        print(f"成功获取到 {len(itemsArray)} 条商品数据")
        print("-" * 80)

        # 解析所有商品数据
        all_items_data = []
        count = 0

        for item in itemsArray:
            item_info = parse_item_info(item)
            if item_info:
                all_items_data.append(item_info)

                # 显示前N个商品
                if count < display_count:
                    print(f"商品 {count + 1}:")
                    for key, value in item_info.items():
                        print(f"  {key}: {value}")
                    print("-" * 50)
                    count += 1

        # 保存数据到JSON文件
        json_filename = f"{search_keyword}.json"
        
        # 构建完整的保存数据结构
        save_data = {
            "search_keyword": search_keyword,
            "total_count": len(all_items_data),
            "crawl_time": time.strftime("%Y-%m-%d %H:%M:%S"),
            "items": all_items_data
        }

        # 保存到JSON文件
        if save_to_json(save_data, json_filename):
            print(f"\n✅ JSON数据保存成功！")
            print(f"📁 文件位置: {os.path.abspath(json_filename)}")
            print(f"📊 总商品数: {len(all_items_data)}")
        else:
            print("\n❌ JSON数据保存失败！")
        
        # 保存到CSV文件
        csv_filename = f"{search_keyword}.csv"
        if save_to_csv(all_items_data, csv_filename):
            print(f"✅ CSV数据保存成功！")
            print(f"📁 文件位置: {os.path.abspath(csv_filename)}")
        
        # 进行数据分析和可视化
        if enable_analysis == 'y':
            df = analyze_taobao_data(all_items_data, search_keyword)
            
    else:
        print("获取数据失败，可能的原因：")
        print("1. Cookie已过期，需要重新获取")
        print("2. API接口变更")
        print("3. 网络请求失败")
        print("\n建议：")
        print("1. 更新cookie（从浏览器登录淘宝后获取）")
        print("2. 检查网络连接")
        print("3. 尝试使用其他API接口")