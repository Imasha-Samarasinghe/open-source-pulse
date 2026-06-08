with language_base as (
    select * from {{ ref('stg_language_stats') }}
),

ranked as (
    select
        language,
        fork_count,
        unique_repos,
        unique_devs,
        forks_per_repo,
        rank() over (order by fork_count desc) as language_rank,
        round(fork_count * 100.0 / sum(fork_count) over (), 2) as pct_of_total_forks
    from language_base
)

select * from ranked
order by language_rank