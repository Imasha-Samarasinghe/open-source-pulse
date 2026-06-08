with repo_base as (
    select * from {{ ref('stg_repo_stats') }}
),

leaderboard as (
    select
        repo_name,
        repo_owner,
        repo_short,
        stars,
        forks,
        pushes,
        pull_requests,
        issues,
        releases,
        unique_contributors,
        engagement_score,
        rank() over (order by stars desc)           as star_rank,
        rank() over (order by forks desc)           as fork_rank,
        rank() over (order by engagement_score desc) as engagement_rank
    from repo_base
    where stars > 0 or forks > 0
)

select * from leaderboard
order by star_rank