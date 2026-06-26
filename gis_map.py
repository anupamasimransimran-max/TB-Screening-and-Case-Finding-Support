import folium

def create_map(data):

    m=folium.Map(
        location=[28.65,77.05],
        zoom_start=10
    )

    for _,row in data.iterrows():

        folium.CircleMarker(
            location=[
                row["Latitude"],
                row["Longitude"]
            ],
            radius=3
        ).add_to(m)

    m.save(
        "outputs/gis_map.html"
    )