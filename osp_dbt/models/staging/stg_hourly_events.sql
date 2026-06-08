with source as (
    select * from {{ source('raw', 'raw_hourly_events') }}
),

renamed as (
    select
        event_date,
        event_hour,
        event_type,
        event_count,
        unique_actors,
        unique_repos
    from source
    where event_type is not null
)

select * from renamed