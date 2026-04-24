select
    destination,
    date_trunc('month', departure_date) as month,
    avg(price) as avg_price,
    min(price) as min_price,
    stddev(price) as volatility,
    count(*) as sample_size
from {{ ref('flight_price_raw') }}
where price is not null
group by 1, 2
order by 1, 2;
