with source as (
    select * from {{ source('raw', 'raw_ai_repos') }}
),

renamed as (
    select
        repo_name,
        repo_owner,
        total_events,
        stars,
        forks,
        pushes,
        unique_devs,
        (stars + forks) as popularity_score
    from source
    where repo_name is not null
)

select * from renamed