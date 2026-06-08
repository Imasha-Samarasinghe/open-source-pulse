with source as (
    select * from {{ source('raw', 'raw_language_stats') }}
),

renamed as (
    select
        language,
        fork_count,
        unique_repos,
        unique_devs,
        round(fork_count / unique_repos, 2) as forks_per_repo
    from source
    where language is not null
)

select * from renamed