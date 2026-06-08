with ai_base as (
    select * from {{ ref('stg_ai_repos') }}
),

enriched as (
    select
        repo_name,
        repo_owner,
        total_events,
        stars,
        forks,
        pushes,
        unique_devs,
        popularity_score,
        rank() over (order by stars desc)         as star_rank,
        rank() over (order by total_events desc)  as activity_rank,
        -- flag known AI categories from repo name
        case
            when lower(repo_name) like '%llm%'
              or lower(repo_name) like '%gpt%'
              or lower(repo_name) like '%claude%'  then 'LLM'
            when lower(repo_name) like '%torch%'
              or lower(repo_name) like '%tensorflow%'
              or lower(repo_name) like '%jax%'     then 'ML Framework'
            when lower(repo_name) like '%diffusion%'
              or lower(repo_name) like '%stable%'
              or lower(repo_name) like '%imagen%'  then 'Image AI'
            when lower(repo_name) like '%langchain%'
              or lower(repo_name) like '%agent%'
              or lower(repo_name) like '%ollama%'  then 'AI Tooling'
            else 'Other AI'
        end as ai_category
    from ai_base
)

select * from enriched
order by star_rank