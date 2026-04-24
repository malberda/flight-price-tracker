select
    date_collected,
    destination,
    avg(price) as avg_price,
    min(price) as min_price,
    max(price) as max_price,
    count(*) as sample_size
from {{ ref('flight_price_raw') }}
where price is not null
group by 1, 2
order by 1, 2;
