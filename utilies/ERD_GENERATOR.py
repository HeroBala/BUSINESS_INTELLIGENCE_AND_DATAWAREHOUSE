from graphviz import Digraph

# Create a new Digraph
erd = Digraph(format='png')
erd.attr(rankdir='LR', fontsize='12')

# Define Fact Tables
fact_tables = {
    'fact_energy_output': [
        'turbine_id', 'timestamp', 'actual_kWh', 'theoretical_kWh',
        'efficiency_ratio', 'grid_export_kWh', 'curtailment_kWh'
    ],
    'fact_weather_conditions': [
        'timestamp', 'turbine_id / site_id', 'wind_speed', 'wind_direction',
        'temperature', 'humidity', 'air_density'
    ],
    'fact_maintenance_logs': [
        'maintenance_id', 'turbine_id', 'timestamp', 'downtime_hours',
        'maintenance_type', 'cost_usd', 'spare_parts_used'
    ],
    'fact_grid_integration': [
        'timestamp', 'turbine_id / farm_id', 'grid_demand_kWh',
        'grid_export_price', 'grid_losses_kWh'
    ],
    'fact_financials': [
        'date', 'farm_id', 'revenue_from_energy_sales',
        'subsidy_or_incentives', 'operational_cost', 'net_profit'
    ]
}

# Define Dimension Tables
dimension_tables = {
    'dim_turbine': [
        'turbine_id', 'farm_id', 'model', 'capacity_MW',
        'rotor_diameter', 'hub_height', 'commission_date', 'manufacturer'
    ],
    'dim_farm': [
        'farm_id', 'farm_name', 'region', 'country', 'latitude', 'longitude',
        'owner_operator'
    ],
    'dim_time': [
        'date_id', 'date', 'hour', 'day', 'week', 'month', 'quarter', 'year', 'season'
    ],
    'dim_weather_station': [
        'station_id', 'location', 'altitude', 'data_source'
    ],
    'dim_maintenance_team': [
        'team_id', 'members_count', 'specialization', 'contractor_or_inhouse'
    ],
    'dim_finance_policy': [
        'policy_id', 'subsidy_type', 'valid_from', 'valid_to'
    ]
}

# Add fact table nodes
for fact, fields in fact_tables.items():
    label = f"<<B>{fact}</B><BR ALIGN='LEFT'/>" + "<BR ALIGN='LEFT'/>".join(fields) + ">"
    erd.node(fact, label=label, shape='box', style='filled', fillcolor='lightyellow')

# Add dimension table nodes
for dim, fields in dimension_tables.items():
    label = f"<<B>{dim}</B><BR ALIGN='LEFT'/>" + "<BR ALIGN='LEFT'/>".join(fields) + ">"
    erd.node(dim, label=label, shape='box', style='filled', fillcolor='lightblue')

# Define relationships between facts and dimensions
relationships = [
    ('fact_energy_output', 'dim_turbine'),
    ('fact_energy_output', 'dim_time'),
    ('fact_weather_conditions', 'dim_turbine'),
    ('fact_weather_conditions', 'dim_weather_station'),
    ('fact_weather_conditions', 'dim_time'),
    ('fact_maintenance_logs', 'dim_turbine'),
    ('fact_maintenance_logs', 'dim_maintenance_team'),
    ('fact_maintenance_logs', 'dim_time'),
    ('fact_grid_integration', 'dim_turbine'),
    ('fact_grid_integration', 'dim_farm'),
    ('fact_grid_integration', 'dim_time'),
    ('fact_financials', 'dim_farm'),
    ('fact_financials', 'dim_time'),
    ('fact_financials', 'dim_finance_policy'),
]

# Add edges
for fact, dim in relationships:
    erd.edge(fact, dim)

# Render diagram to file
erd.render('wind_turbine_erd', cleanup=False)
