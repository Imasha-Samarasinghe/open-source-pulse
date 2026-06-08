with source as (
    select * from {{ source('raw', 'raw_repo_stats') }}
),

renamed as (
    select
        repo_name,
        repo_owner,
        repo_short,
        total_events,
        unique_contributors,
        stars,
        forks,
        pushes,
        pull_requests,
        issues,
        releases,
        -- derived
        (stars + forks + pushes + pull_requests) as engagement_score
    from source
    where repo_name is not null
)

select * from renamed