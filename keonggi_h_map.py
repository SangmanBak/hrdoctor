import pandas as pd
import folium
import json

# 서울시 스타벅스 매장 목록 데이터 불러오기
seoul_starbucks = pd.read_excel('C:/python-bsm/files/경기_hosp_list.xlsx')
print(seoul_starbucks.head())

# 서울시 시군구 행정 경계 지도 파일 불러오기
sgg_geojson_file_path = 'C:/python-bsm/files/sgg_data/경기.geojson'
seoul_sgg_geo = json.load(open(sgg_geojson_file_path, encoding='utf-8'))
print(seoul_sgg_geo['features'][0]['properties'])

# folium을 이용하여 기본 지도 생성
starbucks_map2 = folium.Map(
    location = [37.55279, 127.02845],
    # tiles = 'Stamen Terrain',
    zoom_start = 11
)

starbucks_map2
tooltip = 'Click me!'

# Folium supports displaying different tiles in the same map
# tiles = ['stamenwatercolor', 'cartodbpositron', 'openstreetmap', 'stamenterrain', 'CartoDB dark_matter']
tiles = ['openstreetmap','stamenterrain']
for tile in tiles:
    folium.TileLayer(tile).add_to(starbucks_map2)


# marker cluster 불러오기
from folium.plugins import MarkerCluster
marker_cluster = MarkerCluster().add_to(starbucks_map2)
# --------

# 서울시 시군구 경계가 포함된 지도를 그리기
def style_function(feature):
    return {
        'opacity': 0.7,
        'weight': 3,
        'color': 'blue',
        'fillOpacity': 0,
        'dashArray': '5, 5'
    }

folium.GeoJson(
    seoul_sgg_geo,
    style_function = style_function
).add_to(starbucks_map2)

starbucks_map2

# 지도에 스타벅스 매장위치를 나타내는 마커그리기
count = 0
for idx in seoul_starbucks.index:
    lat = seoul_starbucks.loc[idx, '위도']
    lng = seoul_starbucks.loc[idx, '경도']
    store_type = seoul_starbucks.loc[idx, '병원규모']
    store_name = seoul_starbucks.loc[idx, '병원명']
    
    # 매장 타입별 색상 선택을 위한 조건문
    fillColor = 'gray'  # 기본값
    size = 4            # 기본값
    if store_type == '상급종합병원':
        fillColor = 'purple'
        size = 4
    elif store_type == '종합병원':
        fillColor = 'blue'
        size = 4        
    elif store_type == '준종합병원':
        fillColor = 'red'
        size = 4
    elif store_type == '전문병원':
        fillColor = 'yellow'
        size = 4
    elif store_type == '의원':
        fillColor = 'black'
        size = 4    
    elif store_type == '요양병원':
        fillColor = 'green'
        size = 4 
    elif store_type == '한방병원':
        fillColor = 'brown'
        size = 4 
    elif store_type == '미분류':
        fillColor = 'white'
        size = 4 

    folium.CircleMarker(
    # folium.Marker(
    # folium.PolyLine(
        location=[lat, lng],
        fill = True,
        fill_color = fillColor,
        fill_opacity = 1,
        color = fillColor,
        # popup='{}'.format(store_name),
        popup=folium.Popup(max_width=200,html='%s' % (store_name), parse_html=True),        
        weight = 1,
        tooltip = tooltip,
        radius = size*2
    ).add_to(marker_cluster)
    count += 1

print(f"실제 생성된 마커 수: {count}")

# This code adds the layer selection button
folium.LayerControl().add_to(starbucks_map2)

legend_html = '''
<div style="position: fixed; 
            bottom: 30px; right: 30px; width: 100px; height: 140px; 
            background-color: white; border:1px solid grey; z-index:9999; font-size:10px;
            padding: 5px;">
    <b>🏥 병원 규모 범례</b><br>
    <i style="background:purple; width:6px; height:6px; display:inline-block; margin-right:4px; border-radius:50%;"></i> 상급종합병원<br>
    <i style="background:blue; width:6px; height:6px; display:inline-block; margin-right:4px; border-radius:50%;"></i> 종합병원<br>
    <i style="background:red; width:6px; height:6px; display:inline-block; margin-right:4px; border-radius:50%;"></i> 준종합병원<br>
    <i style="background:yellow; width:6px; height:6px; display:inline-block; margin-right:4px; border-radius:50%;"></i> 전문병원<br>
    <i style="background:black; width:6px; height:6px; display:inline-block; margin-right:4px; border-radius:50%;"></i> 의원<br>
    <i style="background:green; width:6px; height:6px; display:inline-block; margin-right:4px; border-radius:50%;"></i> 요양병원<br>
    <i style="background:brown; width:6px; height:6px; display:inline-block; margin-right:4px; border-radius:50%;"></i> 한방병원<br>
    <i style="background:white; border:1px solid black; width:6px; height:6px; display:inline-block; margin-right:4px; border-radius:50%;"></i> 미분류
</div>
'''

starbucks_map2.get_root().html.add_child(folium.Element(legend_html))

starbucks_map2

# 지도에 스터벅스 매장 위치를 나타내는 서클 마커가 그려진 맵 HTML파일로 저장하기
starbucks_map2.save('C:/python-bsm/files/h_map2_경기.html')

import webbrowser
webbrowser.open('C:/python-bsm/files/h_map2_경기.html')

