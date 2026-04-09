"""
Urban Planner Module
====================
Core logic for analyzing city metrics and generating sustainable planning recommendations.
"""

import numpy as np
from datetime import datetime

class UrbanPlanner:
    """
    Main class for urban planning analysis and recommendations.
    Applies evidence-based planning heuristics and sustainability principles.
    """
    
    def __init__(self, city_name, population, traffic_level, pollution_level, 
                 land_area, green_coverage, infrastructure):
        """
        Initialize the Urban Planner with city parameters.
        
        Args:
            city_name: Name of the city
            population: Population in millions
            traffic_level: 'Low', 'Medium', or 'High'
            pollution_level: Air quality index range
            land_area: Urban area in square kilometers
            green_coverage: Current percentage of green space
            infrastructure: Description of existing infrastructure
        """
        self.city_name = city_name
        self.population = population
        self.traffic_level = traffic_level
        self.pollution_level = pollution_level
        self.land_area = land_area
        self.green_coverage = green_coverage
        self.infrastructure = infrastructure
        
        # Calculate derived metrics
        self.population_size = population * 1_000_000  # Convert to actual number
        self.population_density = self.population_size / land_area
        self.target_green_percentage = 15  # WHO recommendation: 9m² per capita, ~15% of urban area
        
    def analyze(self):
        """
        Perform complete urban planning analysis and generate recommendations.
        
        Returns:
            Dictionary containing all analysis results and recommendations
        """
        
        analysis = {
            # Basic metrics
            'city_name': self.city_name,
            'population': self.population,
            'land_area': self.land_area,
            'population_density': self.population_density,
            
            # Scoring and Assessment
            'sustainability_score': self._calculate_sustainability_score(),
            'livability_index': self._calculate_livability_index(),
            'overall_assessment': self._get_overall_assessment(),
            
            # Traffic Analysis
            'traffic_analysis': self._analyze_traffic(),
            'traffic_recommendations': self._generate_traffic_recommendations(),
            'transport_capacity_needed': self._calculate_transport_capacity(),
            'transport_readiness': self._calculate_transport_readiness(),
            
            # Green Space Planning
            'pollution_analysis': self._analyze_pollution(),
            'green_space_deficit': self.target_green_percentage - self.green_coverage,
            'target_green_percentage': self.target_green_percentage,
            'parks_needed': self._calculate_parks_needed(),
            'trees_to_plant': self._calculate_trees_to_plant(),
            'green_area_needed': self._calculate_green_area_needed(),
            'eco_zones': self._design_eco_zones(),
            
            # Infrastructure
            'infrastructure_requirements': self._generate_infrastructure_requirements(),
            'infrastructure_investment': self._calculate_infrastructure_investment(),
            'road_network_km': self._calculate_road_network(),
            'transit_lines': self._calculate_transit_lines(),
            
            # Sustainability
            'sustainability_initiatives': self._generate_sustainability_initiatives(),
            'co2_reduction': self._calculate_co2_reduction(),
            'annual_carbon_savings': self._calculate_annual_carbon_savings(),
            'energy_efficiency_improvement': self._calculate_energy_efficiency(),
            'renewable_energy_target': self._calculate_renewable_energy_target(),
            'water_saved_ml': self._calculate_water_savings(),
            'waste_diversion_percent': self._calculate_waste_diversion(),
        }
        
        return analysis
    
    # ========================================================================
    # SCORING AND ASSESSMENT METHODS
    # ========================================================================
    
    def _calculate_sustainability_score(self):
        """Calculate overall sustainability score (0-100)."""
        score = 50  # Base score
        
        # Green coverage impact
        green_bonus = (self.green_coverage / self.target_green_percentage) * 20
        score += min(green_bonus, 20)
        
        # Pollution impact
        pollution_impact = self._get_pollution_factor()
        score += pollution_impact
        
        # Traffic impact
        traffic_impact = self._get_traffic_factor()
        score += traffic_impact
        
        # Population density impact (higher density = more efficient)
        if self.population_density > 300:
            score += 10
        elif self.population_density > 150:
            score += 5
        
        return min(max(score, 0), 100)
    
    def _calculate_livability_index(self):
        """Calculate livability index (0-100)."""
        score = 50
        
        # Green spaces improve livability significantly
        green_bonus = (self.green_coverage / 20) * 15  # 20% is ideal
        score += green_bonus
        
        # Traffic congestion reduces livability
        if self.traffic_level == "Low":
            score += 15
        elif self.traffic_level == "Medium":
            score += 5
        else:
            score -= 10
        
        # Pollution impact
        pollution_factor = self._get_pollution_factor()
        score += pollution_factor
        
        # Population density (moderate density is better)
        if 150 < self.population_density < 500:
            score += 10
        elif self.population_density > 800:
            score -= 5
        
        return min(max(score, 0), 100)
    
    def _get_overall_assessment(self):
        """Generate overall assessment text."""
        score = self._calculate_sustainability_score()
        
        if score >= 80:
            return "Excellent - High sustainability and livability potential"
        elif score >= 60:
            return "Good - Solid foundation with improvement opportunities"
        elif score >= 40:
            return "Fair - Significant improvements needed in multiple areas"
        else:
            return "Critical - Urgent intervention required for sustainability"
    
    # ========================================================================
    # TRAFFIC ANALYSIS & RECOMMENDATIONS
    # ========================================================================
    
    def _analyze_traffic(self):
        """Generate traffic situation analysis text."""
        analysis = f"Current traffic level is {self.traffic_level}. "
        
        if self.traffic_level == "High":
            analysis += "This indicates significant congestion with potential impacts on air quality and commute times. "
            analysis += "Urgent need for public transportation expansion and urban density optimization."
        elif self.traffic_level == "Medium":
            analysis += "Moderate congestion levels suggest room for proactive improvements. "
            analysis += "Balanced approach between capacity expansion and demand management is needed."
        else:
            analysis += "Low congestion is positive. Focus should be on maintaining current levels while supporting growth."
        
        return analysis
    
    def _generate_traffic_recommendations(self):
        """Generate specific traffic optimization recommendations."""
        recommendations = []
        
        # Base recommendations
        base_recs = [
            {
                'title': 'Expand Public Transport Network',
                'description': f'Develop metro/BRT system to handle {self._calculate_transport_capacity():.0f}K daily commuters. Priority: Create rapid transit corridors along main traffic arteries.',
                'priority': 10
            },
            {
                'title': 'Implement Smart Traffic Management',
                'description': 'Deploy AI-powered traffic signals, real-time congestion monitoring, and dynamic routing. Can reduce congestion by 15-25%.',
                'priority': 9
            },
            {
                'title': 'Promote Cycling & Pedestrian Infrastructure',
                'description': f'Build {self.land_area * 0.05:.0f} km of protected bike lanes and {self.land_area * 0.08:.0f} km of pedestrian paths. Target: 25% trips by active transport.',
                'priority': 8
            },
            {
                'title': 'Develop Park-and-Ride Facilities',
                'description': f'Create {self.population / 0.5:.0f} P&R spaces at transit hubs to encourage modal shift from personal vehicles.',
                'priority': 8
            },
            {
                'title': 'Implement Congestion Pricing',
                'description': 'Introduce time-based congestion charging in central business district. Revenue funds public transport. Can reduce vehicle trips by 10-20%.',
                'priority': 7
            },
        ]
        
        # Filter by traffic level
        if self.traffic_level == "High":
            recommendations = base_recs[:3]  # Focus on top 3
        elif self.traffic_level == "Medium":
            recommendations = base_recs[1:4]  # Middle recommendations
        else:
            recommendations = [base_recs[2], base_recs[3]]  # Maintenance focused
        
        return recommendations
    
    def _calculate_transport_capacity(self):
        """Calculate required public transport capacity (in thousands per day)."""
        # Assume 40% of trips are commute-related
        daily_trips = self.population_size * 0.4
        # Assume 70% should be on public transport
        transport_capacity = (daily_trips * 0.7) / 1000
        return transport_capacity
    
    def _calculate_transport_readiness(self):
        """Calculate how ready the city is for current transport demand (0-10)."""
        capacity_needed = self._calculate_transport_capacity()
        # Assume average city has 0.5K capacity per million population
        current_capacity = self.population * 0.5
        
        if current_capacity >= capacity_needed:
            return 10
        elif current_capacity >= capacity_needed * 0.7:
            return 7
        elif current_capacity >= capacity_needed * 0.4:
            return 4
        else:
            return 2
    
    # ========================================================================
    # POLLUTION & ENVIRONMENT ANALYSIS
    # ========================================================================
    
    def _analyze_pollution(self):
        """Generate pollution situation analysis text."""
        analysis = f"Current pollution level: {self.pollution_level}. "
        
        if "Very High" in self.pollution_level:
            analysis += "Critical air quality issue requiring immediate intervention. "
            analysis += f"Increasing green coverage by {self.target_green_percentage - self.green_coverage:.0f}% can significantly improve air quality. "
            analysis += "Recommend transition to 100% renewable energy within 10 years."
        elif "High" in self.pollution_level:
            analysis += "Elevated pollution levels affecting public health. "
            analysis += "Urgent need for emission reduction strategies and green space expansion."
        elif "Moderate" in self.pollution_level:
            analysis += "Moderate pollution levels. "
            analysis += "Targeted interventions in high-traffic areas can improve air quality substantially."
        else:
            analysis += "Good air quality. Maintain current standards through continued environmental management."
        
        return analysis
    
    def _get_pollution_factor(self):
        """Get pollution level as numeric factor for scoring."""
        if "Very High" in self.pollution_level:
            return -15
        elif "High" in self.pollution_level:
            return -5
        elif "Moderate" in self.pollution_level:
            return 5
        else:
            return 15
    
    # ========================================================================
    # GREEN SPACE & ECO-ZONE PLANNING
    # ========================================================================
    
    def _calculate_parks_needed(self):
        """Calculate number of parks needed based on city size."""
        # Target: 1 park per 50,000 people
        parks = max(self.population_size / 50000, 3)
        return int(parks)
    
    def _calculate_trees_to_plant(self):
        """Calculate number of trees to plant."""
        # Target tree canopy area
        target_tree_area_sq_km = self.land_area * 0.05  # 5% canopy coverage
        current_tree_area_sq_km = self.land_area * (self.green_coverage / 100) * 0.7  # Assume 70% of green is trees
        
        # Average tree covers ~30 square meters
        area_to_plant = max(target_tree_area_sq_km - current_tree_area_sq_km, 0)
        trees = (area_to_plant * 1_000_000) / 30
        
        return trees
    
    def _calculate_green_area_needed(self):
        """Calculate additional green space area needed (sq km)."""
        current_green_area = self.land_area * (self.green_coverage / 100)
        target_green_area = self.land_area * (self.target_green_percentage / 100)
        return max(target_green_area - current_green_area, 0)
    
    def _design_eco_zones(self):
        """Design specific eco-zones for the city."""
        num_zones = max(int(self.land_area / 100), 2)
        zones = []
        
        zone_types = [
            {
                'name': 'Urban Forest Reserve',
                'trees': int(self._calculate_trees_to_plant() * 0.4),
                'benefits': ['Carbon sequestration', 'Cooling', 'Biodiversity']
            },
            {
                'name': 'Wetland Conservation Area',
                'trees': int(self._calculate_trees_to_plant() * 0.2),
                'benefits': ['Water filtration', 'Biodiversity', 'Flood control']
            },
            {
                'name': 'Community Recreation Zones',
                'trees': int(self._calculate_trees_to_plant() * 0.25),
                'benefits': ['Public health', 'Recreation', 'Social cohesion']
            },
            {
                'name': 'Green Corridors',
                'trees': int(self._calculate_trees_to_plant() * 0.15),
                'benefits': ['Wildlife connectivity', 'Urban cooling', 'Walking routes']
            }
        ]
        
        area_per_zone = self._calculate_green_area_needed() / num_zones if num_zones > 0 else 0
        
        for i, zone_type in enumerate(zone_types[:num_zones]):
            zone = zone_type.copy()
            zone['area'] = area_per_zone
            zones.append(zone)
        
        return zones
    
    # ========================================================================
    # INFRASTRUCTURE PLANNING
    # ========================================================================
    
    def _generate_infrastructure_requirements(self):
        """Generate detailed infrastructure requirements list."""
        requirements = [
            {
                'Item': 'Metro/Rapid Transit Lines',
                'Quantity': int(self._calculate_transit_lines()),
                'Unit': 'lines',
                'Cost': f'${self._calculate_infrastructure_investment() * 0.3:.1f}M'
            },
            {
                'Item': 'Bus Rapid Transit (BRT)',
                'Quantity': int(self.land_area / 50),
                'Unit': 'corridors',
                'Cost': f'${self._calculate_infrastructure_investment() * 0.15:.1f}M'
            },
            {
                'Item': 'Road Network Expansion',
                'Quantity': int(self._calculate_road_network() * 0.3),
                'Unit': 'km',
                'Cost': f'${self._calculate_infrastructure_investment() * 0.2:.1f}M'
            },
            {
                'Item': 'Cycling Infrastructure',
                'Quantity': int(self.land_area * 0.08),
                'Unit': 'km',
                'Cost': f'${self._calculate_infrastructure_investment() * 0.05:.1f}M'
            },
            {
                'Item': 'Water Supply & Sanitation',
                'Quantity': int(self.population_size / 100000),
                'Unit': 'systems',
                'Cost': f'${self._calculate_infrastructure_investment() * 0.1:.1f}M'
            },
            {
                'Item': 'Renewable Energy Plants',
                'Quantity': int(self.population / 1),
                'Unit': 'MW capacity',
                'Cost': f'${self._calculate_infrastructure_investment() * 0.1:.1f}M'
            },
            {
                'Item': 'Smart Waste Management',
                'Quantity': int(self.population_size / 50000),
                'Unit': 'facilities',
                'Cost': f'${self._calculate_infrastructure_investment() * 0.05:.1f}M'
            },
            {
                'Item': 'Green Parks & Gardens',
                'Quantity': self._calculate_parks_needed(),
                'Unit': 'parks',
                'Cost': f'${self._calculate_infrastructure_investment() * 0.05:.1f}M'
            }
        ]
        return requirements
    
    def _calculate_infrastructure_investment(self):
        """Calculate total infrastructure investment needed (in millions USD)."""
        # Base cost: $200 per capita for infrastructure
        per_capita_cost = 200
        total_cost = (self.population_size / 1_000_000) * per_capita_cost
        
        # Adjustment factor based on traffic and pollution levels
        if self.traffic_level == "High":
            total_cost *= 1.3
        elif self.traffic_level == "Medium":
            total_cost *= 1.1
        
        if "High" in self.pollution_level:
            total_cost *= 1.2
        
        return total_cost
    
    def _calculate_road_network(self):
        """Calculate total road network needed (km)."""
        # Standard: 8-10 km of roads per sq km for medium density
        return self.land_area * 8.5
    
    def _calculate_transit_lines(self):
        """Calculate number of transit lines needed."""
        # Rule of thumb: 1 line per 500,000 people
        lines = self.population_size / 500_000
        return max(lines, 2)
    
    # ========================================================================
    # SUSTAINABILITY INITIATIVES
    # ========================================================================
    
    def _generate_sustainability_initiatives(self):
        """Generate specific sustainability initiatives."""
        initiatives = [
            {
                'name': 'Renewable Energy Transition',
                'description': f'Transition to {self._calculate_renewable_energy_target()}% renewable energy via solar, wind, and hydro projects.',
                'impact': f'{self._calculate_co2_reduction():.0f}% reduction'
            },
            {
                'name': 'Green Building Standards',
                'description': 'Mandate LEED/Green Building certification for all new construction. Retrofit 30% of existing buildings.',
                'impact': '25% energy savings'
            },
            {
                'name': 'Circular Economy Program',
                'description': f'Implement zero-waste policy with {self._calculate_waste_diversion():.0f}% waste diversion and recycling targets.',
                'impact': f'{self._calculate_waste_diversion():.0f}% landfill reduction'
            },
            {
                'name': 'Water Conservation',
                'description': f'Deploy rainwater harvesting and smart irrigation. Target: Save {self._calculate_water_savings():.0f}ML annually.',
                'impact': f'{self._calculate_water_savings():.0f}ML water saved'
            },
            {
                'name': 'Urban Agriculture',
                'description': 'Establish community gardens and rooftop farms on 20% of rooftops. Local food production and employment.',
                'impact': 'Food security + employment'
            },
            {
                'name': 'Climate Resilience Program',
                'description': 'Flood management systems, heat-resilient infrastructure, and early warning systems for extreme weather.',
                'impact': 'Risk reduction'
            }
        ]
        return initiatives
    
    def _calculate_co2_reduction(self):
        """Calculate CO2 reduction percentage target."""
        base_reduction = 30  # Base 30% by 2030
        
        # Additional reduction based on pollution level
        if "Very High" in self.pollution_level:
            base_reduction += 20
        elif "High" in self.pollution_level:
            base_reduction += 10
        
        # Additional based on traffic
        if self.traffic_level == "High":
            base_reduction += 15
        
        return min(base_reduction, 80)  # Cap at 80%
    
    def _calculate_annual_carbon_savings(self):
        """Calculate annual carbon savings in tons."""
        # Average: 5 tons CO2 per capita annually
        base_emissions = self.population_size * 5
        reduction_percent = self._calculate_co2_reduction() / 100
        return base_emissions * reduction_percent
    
    def _calculate_energy_efficiency(self):
        """Calculate energy efficiency improvement percentage."""
        base_improvement = 25
        
        if self.traffic_level == "High":
            base_improvement += 15
        
        if self.population_density > 300:
            base_improvement += 10
        
        return min(base_improvement, 50)
    
    def _calculate_renewable_energy_target(self):
        """Calculate renewable energy target percentage."""
        base_target = 50
        
        if "High" in self.pollution_level or "Very High" in self.pollution_level:
            base_target = 75
        
        return min(base_target, 90)
    
    def _calculate_water_savings(self):
        """Calculate annual water savings in million liters."""
        # Average: 800L per capita per day, 30% reduction target
        daily_consumption = self.population_size * 0.8  # in million liters
        annual_consumption = daily_consumption * 365
        return annual_consumption * 0.30
    
    def _calculate_waste_diversion(self):
        """Calculate waste diversion target percentage."""
        base_diversion = 40
        
        if self.population_density > 300:
            base_diversion += 10
        
        return min(base_diversion, 75)
    
    # ========================================================================
    # TRAFFIC FACTOR CALCULATIONS
    # ========================================================================
    
    def _get_traffic_factor(self):
        """Get traffic level as numeric factor for scoring."""
        if self.traffic_level == "Low":
            return 15
        elif self.traffic_level == "Medium":
            return 5
        else:
            return -10
