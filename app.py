import math, random, time
from datetime import datetime
import pandas as pd
import streamlit as st
import pydeck as pdk

st.set_page_config(page_title="IoT Vehicle Tracker", page_icon="🚗", layout="wide")
st.title("🚗 IoT Vehicle Tracking & Theft Prevention")
st.caption("Educational simulation dashboard — GPS, geofence alerts, and simulated lock controls. No real vehicle/ignition control.")

if "locked" not in st.session_state: st.session_state.locked=False
if "history" not in st.session_state:
    st.session_state.history=[{"time":datetime.now().strftime("%H:%M:%S"),"lat":26.9124,"lon":75.7873,"speed":0.0}]

base_lat,base_lon=26.9124,75.7873
c1,c2,c3=st.columns(3)
c1.metric("Vehicle status","🔒 LOCKED" if st.session_state.locked else "🔓 UNLOCKED")
latest=st.session_state.history[-1]
c2.metric("Current speed",f'{latest["speed"]:.1f} km/h')
c3.metric("GPS coordinates",f'{latest["lat"]:.5f}, {latest["lon"]:.5f}')

st.subheader("Remote control (simulation only)")
a,b,c=st.columns(3)
if a.button("🔒 LOCK (Simulate)",use_container_width=True):
    st.session_state.locked=True
    st.session_state.history.append({"time":datetime.now().strftime("%H:%M:%S"),"lat":latest["lat"],"lon":latest["lon"],"speed":latest["speed"]})
    st.success("Simulation status changed to LOCKED.")
if b.button("🔓 UNLOCK (Simulate)",use_container_width=True):
    st.session_state.locked=False
    st.session_state.history.append({"time":datetime.now().strftime("%H:%M:%S"),"lat":latest["lat"],"lon":latest["lon"],"speed":latest["speed"]})
    st.success("Simulation status changed to UNLOCKED.")
if c.button("📍 Generate simulated GPS point",use_container_width=True):
    lat=base_lat+random.uniform(-0.006,0.006)
    lon=base_lon+random.uniform(-0.006,0.006)
    speed=random.uniform(0,45)
    st.session_state.history.append({"time":datetime.now().strftime("%H:%M:%S"),"lat":lat,"lon":lon,"speed":speed})
    if st.session_state.locked and speed>5:
        st.warning("⚠️ Geofence / movement alert: movement detected while locked.")
    else: st.info("New simulated GPS point added.")

df=pd.DataFrame(st.session_state.history)
st.subheader("Live location map (simulated)")
layer=pdk.Layer("ScatterplotLayer",data=df,get_position="[lon, lat]",get_radius=90,get_fill_color=[220,55,55,180],pickable=True)
view=pdk.ViewState(latitude=float(latest["lat"]),longitude=float(latest["lon"]),zoom=13,pitch=0)
st.pydeck_chart(pdk.Deck(layers=[layer],initial_view_state=view,tooltip={"text":"GPS point"}),use_container_width=True)

st.subheader("Route history & telemetry")
st.dataframe(df, use_container_width=True, hide_index=True)
st.line_chart(df.set_index("time")[["speed"]])
st.download_button("Download history CSV",df.to_csv(index=False),"vehicle_route_history.csv","text/csv")

st.sidebar.header("Geofence settings")
radius=st.sidebar.slider("Geofence radius (simulation)",50,1000,200,50)
st.sidebar.write(f"Reference point: {base_lat:.4f}, {base_lon:.4f}")
dist_m=math.sqrt((latest["lat"]-base_lat)**2+(latest["lon"]-base_lon)**2)*111000
st.sidebar.metric("Approx. distance from reference",f"{dist_m:.0f} m")
if dist_m>radius: st.sidebar.warning("Vehicle outside simulated geofence")
else: st.sidebar.success("Vehicle inside simulated geofence")
st.sidebar.info("All coordinates and lock states are simulated. Do not connect this demo to a real vehicle.")
