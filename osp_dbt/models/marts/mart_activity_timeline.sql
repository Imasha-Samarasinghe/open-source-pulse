with hourly_base as (
    select * from {{ ref('stg_hourly_events') }}
),

pivoted as (
    select
        event_hour,
        sum(event_count)                                                    as total_events,
        sum(unique_actors)                                                  as total_actors,
        sum(unique_repos)                                                   as total_repos,
        sum(case when event_type = 'PushEvent'        then event_count else 0 end) as push_events,
        sum(case when event_type = 'WatchEvent'       then event_count else 0 end) as star_events,
        sum(case when event_type = 'ForkEvent'        then event_count else 0 end) as fork_events,
        sum(case when event_type = 'PullRequestEvent' then event_count else 0 end) as pr_events,
        sum(case when event_type = 'IssuesEvent'      then event_count else 0 end) as issue_events,
        sum(case when event_type = 'CreateEvent'      then event_count else 0 end) as create_events,
        sum(case when event_type = 'DeleteEvent'      then event_count else 0 end) as delete_events,
        sum(case when event_type = 'ReleaseEvent'     then event_count else 0 end) as release_events
    from hourly_base
    group by event_hour
)

select
    event_hour,
    total_events,
    total_actors,
    total_repos,
    push_events,
    star_events,
    fork_events,
    pr_events,
    issue_events,
    create_events,
    delete_events,
    release_events,
    round(push_events * 100.0  / nullif(total_events, 0), 1) as push_pct,
    round(star_events * 100.0  / nullif(total_events, 0), 1) as star_pct,
    round(fork_events * 100.0  / nullif(total_events, 0), 1) as fork_pct
from pivoted
order by event_hour