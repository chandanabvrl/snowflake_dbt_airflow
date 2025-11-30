select
    o_orderkey as order_key,
    o_custkey as customer_key,
    o_orderstatus as order_code,
    o_totalprice as toal_price,
    o_orderdate as order_date,
    o_orderstatus as status_code
from
    {{ source('tpch','orders') }}