SCHEMA = """
You are querying a European Football (Soccer) SQLite database.
Use only the tables and columns listed below. Do not reference any column not shown here.

-- Country: maps country IDs to names
CREATE TABLE Country (
    id      INTEGER PRIMARY KEY,
    name    TEXT
);

-- League: each league belongs to a country
CREATE TABLE League (
    id          INTEGER PRIMARY KEY,
    country_id  INTEGER,  -- references Country.id
    name        TEXT
);

-- Match: one row per match
-- Join to Team via home_team_api_id / away_team_api_id = Team.team_api_id
-- Join to Player via home_player_1..11 / away_player_1..11 = Player.player_api_id
CREATE TABLE Match (
    id                  INTEGER PRIMARY KEY,
    country_id          INTEGER,  -- references Country.id
    league_id           INTEGER,  -- references League.id
    season              TEXT,     -- format: '2008/2009'
    stage               INTEGER,
    date                TEXT,     -- format: 'YYYY-MM-DD HH:MM:SS'
    match_api_id        INTEGER,
    home_team_api_id    INTEGER,  -- references Team.team_api_id
    away_team_api_id    INTEGER,  -- references Team.team_api_id
    home_team_goal      INTEGER,
    away_team_goal      INTEGER,
    home_player_1       INTEGER,  -- references Player.player_api_id
    home_player_2       INTEGER,
    home_player_3       INTEGER,
    home_player_4       INTEGER,
    home_player_5       INTEGER,
    home_player_6       INTEGER,
    home_player_7       INTEGER,
    home_player_8       INTEGER,
    home_player_9       INTEGER,
    home_player_10      INTEGER,
    home_player_11      INTEGER,
    away_player_1       INTEGER,  -- references Player.player_api_id
    away_player_2       INTEGER,
    away_player_3       INTEGER,
    away_player_4       INTEGER,
    away_player_5       INTEGER,
    away_player_6       INTEGER,
    away_player_7       INTEGER,
    away_player_8       INTEGER,
    away_player_9       INTEGER,
    away_player_10      INTEGER,
    away_player_11      INTEGER
);

-- Player: one row per player
CREATE TABLE Player (
    id                  INTEGER PRIMARY KEY,
    player_api_id       INTEGER,  -- used for joins to Match and Player_Attributes
    player_name         TEXT,
    player_fifa_api_id  INTEGER,
    birthday            TEXT,     -- format: 'YYYY-MM-DD HH:MM:SS'
    height              REAL,     -- centimetres
    weight              INTEGER   -- pounds
);

-- Player_Attributes: FIFA-style ratings, multiple snapshots per player over time
-- Use MAX(date) subquery or GROUP BY player_api_id to get the latest snapshot
-- Join to Player via player_api_id = Player.player_api_id
CREATE TABLE Player_Attributes (
    id                      INTEGER PRIMARY KEY,
    player_fifa_api_id      INTEGER,
    player_api_id           INTEGER,  -- references Player.player_api_id
    date                    TEXT,
    overall_rating          INTEGER,
    potential               INTEGER,
    preferred_foot          TEXT,     -- 'right' or 'left'
    attacking_work_rate     TEXT,
    defensive_work_rate     TEXT,
    crossing                INTEGER,
    finishing               INTEGER,
    heading_accuracy        INTEGER,
    short_passing           INTEGER,
    volleys                 INTEGER,
    dribbling               INTEGER,
    curve                   INTEGER,
    free_kick_accuracy      INTEGER,
    long_passing            INTEGER,
    ball_control            INTEGER,
    acceleration            INTEGER,
    sprint_speed            INTEGER,
    agility                 INTEGER,
    reactions               INTEGER,
    balance                 INTEGER,
    shot_power              INTEGER,
    jumping                 INTEGER,
    stamina                 INTEGER,
    strength                INTEGER,
    long_shots              INTEGER,
    aggression              INTEGER,
    interceptions           INTEGER,
    positioning             INTEGER,
    vision                  INTEGER,
    penalties               INTEGER,
    marking                 INTEGER,
    standing_tackle         INTEGER,
    sliding_tackle          INTEGER,
    gk_diving               INTEGER,
    gk_handling             INTEGER,
    gk_kicking              INTEGER,
    gk_positioning          INTEGER,
    gk_reflexes             INTEGER
);

-- Team: one row per club
CREATE TABLE Team (
    id                  INTEGER PRIMARY KEY,
    team_api_id         INTEGER,  -- used for joins to Match and Team_Attributes
    team_fifa_api_id    INTEGER,
    team_long_name      TEXT,
    team_short_name     TEXT
);

-- Team_Attributes: FIFA-style tactical ratings, multiple snapshots per team over time
-- Use MAX(date) subquery or GROUP BY team_api_id to get the latest snapshot
-- Join to Team via team_api_id = Team.team_api_id
CREATE TABLE Team_Attributes (
    id                              INTEGER PRIMARY KEY,
    team_fifa_api_id                INTEGER,
    team_api_id                     INTEGER,  -- references Team.team_api_id
    date                            TEXT,
    buildUpPlaySpeed                INTEGER,
    buildUpPlaySpeedClass           TEXT,
    buildUpPlayDribbling            INTEGER,
    buildUpPlayDribblingClass       TEXT,
    buildUpPlayPassing              INTEGER,
    buildUpPlayPassingClass         TEXT,
    buildUpPlayPositioningClass     TEXT,
    chanceCreationPassing           INTEGER,
    chanceCreationPassingClass      TEXT,
    chanceCreationCrossing          INTEGER,
    chanceCreationCrossingClass     TEXT,
    chanceCreationShooting          INTEGER,
    chanceCreationShootingClass     TEXT,
    chanceCreationPositioningClass  TEXT,
    defencePressure                 INTEGER,
    defencePressureClass            TEXT,
    defenceAggression               INTEGER,
    defenceAggressionClass          TEXT,
    defenceTeamWidth                INTEGER,
    defenceTeamWidthClass           TEXT,
    defenceDefenderLineClass        TEXT
);
"""
