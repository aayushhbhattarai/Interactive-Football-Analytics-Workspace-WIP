import plotly.express as px
import mplsoccer
import pandas
import soccerdata

fbref = soccerdata.FBref(leagues='ENG-Premier League', seasons='2025-26')

passing_df = fbref.read_player_season_stats(stat_type='standard')

passing_df.columns = [f"{col[0]}_{col[1]}" if col[1] else col[0] for col in passing_df.columns]

filtered_df = passing_df[passing_df['Playing Time_Min'] > 1000]

filtered_df = filtered_df.reset_index()

fig = px.scatter(
    data_frame=filtered_df,
    x='Performance_Ast',
    y='Performance_Gls',
    hover_name='player',
    title='Premier League Goals vs Assists'
)

fig.show()


