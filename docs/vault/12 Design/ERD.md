---
type: "design"
tags: [design, architecture]
---
# ERD

Target data model for the release. Existing tables are `users.User` and `plants.Plant`; everything else is added sprint by sprint.

```mermaid
erDiagram
  USER ||--o{ USER_PLANT : owns
  PLANT ||--o{ USER_PLANT : "is species of"
  USER_PLANT ||--o{ CARE_TASK : schedules
  USER_PLANT ||--o{ GROWTH_LOG : records
  USER ||--o{ JOURNAL_ENTRY : writes
  USER_PLANT |o--o{ JOURNAL_ENTRY : tags
  USER ||--o{ SCAN : requests
  USER ||--o{ CONVERSATION : chats
  CONVERSATION ||--o{ CHAT_MESSAGE : contains
  USER ||--o{ AI_USAGE : "daily counter"
  USER ||--o{ POINTS_ENTRY : earns
  USER ||--o{ USER_BADGE : unlocks
  BADGE ||--o{ USER_BADGE : awarded
  LEAGUE_GROUP ||--o{ LEAGUE_MEMBERSHIP : has
  USER ||--o{ LEAGUE_MEMBERSHIP : joins
  USER ||--o{ POST : authors
  POST ||--o{ POST_PHOTO : has
  POST ||--o{ COMMENT : has
  POST ||--o{ LIKE : receives
  POST ||--o{ SAVE : receives
  USER ||--o{ FOLLOW : "follower/followee"
  USER ||--o{ BLOCK : blocks
  USER ||--o{ REPORT : files
  USER ||--o{ NOTIFICATION : receives
  USER ||--o{ PUSH_TOKEN : registers
  THREAD ||--o{ MESSAGE : contains
  USER ||--o{ THREAD : participates
  USER ||--o{ BLOG_POST : submits

  USER {
    int id
    string username UK
    string email UK
    string google_sub
    string avatar_url
    string bio
    string city
    decimal lat
    decimal lon
    string language
    bool is_private
    int points_total
    int level
    string league_tier
    int streak_count
    date last_active
    datetime deletion_requested_at
  }
  PLANT {
    int id
    string name
    string name_urdu
    string scientific_name
    string category
    string care_level
    int water_frequency_days
    string sunlight
    int temperature_min
    int temperature_max
    text description
    text description_urdu
    bool indoor
    string image_url
  }
  USER_PLANT {
    int id
    string nickname
    string photo_url
    string location
    date acquired_on
    string health
    int water_interval_days
    datetime next_water_at
  }
  CARE_TASK {
    int id
    string kind
    datetime due_at
    datetime done_at
    string status
  }
  GROWTH_LOG {
    int id
    date logged_on
    decimal height_cm
    string photo_url
    text note
  }
  JOURNAL_ENTRY {
    int id
    string title
    text body
    json photos
    datetime created_at
  }
  SCAN {
    int id
    string kind
    string image_url
    json result
    datetime created_at
  }
  CONVERSATION {
    int id
    string title
    datetime updated_at
  }
  CHAT_MESSAGE {
    int id
    string role
    text content
    datetime created_at
  }
  AI_USAGE {
    date day
    int scans
    int chats
  }
  POINTS_ENTRY {
    int id
    string source
    int points
    string ref
    datetime created_at
  }
  BADGE {
    string code PK
    string name
    string icon
    json rule
  }
  LEAGUE_GROUP {
    int id
    date week_start
    string tier
  }
  LEAGUE_MEMBERSHIP {
    int weekly_points
    string result
  }
  POST {
    int id
    text caption
    bool hidden
    datetime created_at
  }
  POST_PHOTO {
    int id
    string url
    int order
  }
  COMMENT {
    int id
    int parent_id
    text body
    datetime created_at
  }
  FOLLOW {
    int follower_id
    int followee_id
    string status
  }
  REPORT {
    int id
    string target_type
    int target_id
    string reason
    string status
  }
  NOTIFICATION {
    int id
    string kind
    int actor_id
    json payload
    datetime read_at
  }
  THREAD {
    int id
    int user_a
    int user_b
    datetime last_message_at
  }
  MESSAGE {
    int id
    text body
    datetime created_at
    datetime read_at
  }
  BLOG_POST {
    int id
    string title
    text body
    string cover_url
    string status
  }
```
Also: `SeasonalTip`, `WeatherCache`, `NurseryCache`, `AICapConfig` (singleton), `LevelThreshold`.

## Related
- [[Architecture (C4)]]
- [[API Index]]
