import React from "react";

const Card = ({ title, children }) => (
  <div className="bg-white border border-slate-200 rounded-2xl shadow-sm p-8 w-full">
    <h2 className="text-2xl font-bold text-slate-900 mb-6 text-center border-b pb-3">
      {title}
    </h2>
    <div className="text-slate-700 text-lg leading-8 space-y-4">
      {children}
    </div>
  </div>
);

const List = ({ items }) => {
  if (!items || !Array.isArray(items) || items.length === 0) {
    return <p className="italic text-slate-400">No data available</p>;
  }
  return (
    <ul className="list-disc ml-6 space-y-2">
      {items.map((item, i) => (
        <li key={i}>
          {typeof item === "string" ? item : JSON.stringify(item)}
        </li>
      ))}
    </ul>
  );
};

const ResultDisplay = ({ result }) => {
  // If result is null or result.result doesn't exist yet, show loading
  if (!result) {
    return (
      <div className="text-center mt-10 text-slate-500 italic">
        Generating your strategy...
      </div>
    );
  }

  const data = result;

  return (
    <div className="w-full max-w-5xl mx-auto flex flex-col gap-8 mt-10">
      {/* MARKET RESEARCH */}
      <Card title="Market Research">
        <p><strong>Market Summary:</strong></p>
        <p>{data.market_research?.market_summary}</p>
        <p><strong>Key Trends:</strong></p>
        <List items={data.market_research?.key_trends} />
        <p><strong>Customer Needs:</strong></p>
        <List items={data.market_research?.customer_needs} />
        <p><strong>Pricing Table:</strong></p>    
        <List items={data.market_research?.pricing_table} />
        <p><strong>Competitors:</strong></p>
        <List items={data.market_research?.competitors} />
        <p><strong>Customer Personas:</strong></p>
        <List items={data.market_research?.customer_personas} />
        <p><strong>Opportunities:</strong></p>
        <List items={data.market_research?.opportunities} />
      </Card>

      {/* BUSINESS PLAN */}
      <Card title="Business Plan">
        <p><strong>Business Overview:</strong></p>
        <p>{data.business_plan?.business_overview}</p>
        <p><strong>Target Customers:</strong></p>
        <List items={data.business_plan?.target_customers} />
        <p><strong>Value Proposition:</strong></p>
        <p>{data.business_plan?.value_proposition}</p>
        <p><strong>Revenue Model:</strong></p>
        <List items={data.business_plan?.revenue_model} />
        <p><strong>Cost Structure:</strong></p>
        <List items={data.business_plan?.cost_structure} />
        <p><strong>Pricing Strategy:</strong> {data.business_plan?.pricing_strategy}</p>
        <List items={data.business_plan?.go_to_market_plan} />
      </Card>

      {/* BRAND IDENTITY */}
      <Card title="Brand Identity">
        <p><strong>Brand Name:</strong> {data.branding?.brand_name}</p>
        <h2>Name Options</h2>
        <List items={data.branding?.name_options} />
        <p><strong>Slogan:</strong></p>     
        <p>{data.branding?.slogan}</p>
        <p><strong>Brand Personality:</strong></p>  
        <List items={data.branding?.brand_personality} />
        <p><strong>Tone of Voice:</strong> {data.branding?.tone_of_voice}</p>
        
      </Card>

      {/* MARKETING STRATEGY */}
      <Card title="Marketing Strategy">
        <p><strong>Marketing Channels:</strong></p>
        <List items={data.marketing?.channels} />
        <p><strong>Campaign Ideas:</strong></p>
        <List items={data.marketing?.campaign_ideas} />
        <p><strong>Sample Ad Copy:</strong></p>
        <List items={data.marketing?.sample_ad_copy} />
        <p><strong>Messaging Guidelines:</strong></p>
        <List items={data.marketing?.messaging_guidelines} />
      </Card>

      {/* EXECUTION PLAN */}
      <Card title="Execution Plan">
        <p><strong>Execution Roadmap:</strong></p>
        <List items={data.execution?.execution_roadmap} />
        <p><strong>Resource Requirements:</strong></p>
        <List items={data.execution?.resource_requirements} />
        <p><strong>Budget:</strong></p>
        <List items={data.execution?.budget} />
        <p><strong>Staffing Plan:</strong></p>
        <List items={data.execution?.staffing_plan} />
        <p><strong>Timeline:</strong></p>
        <List items={data.execution?.timeline} />
        <p><strong>First 7 Days Action Plan:</strong></p>
        <List items={data.execution?.first_7_days_action_plan} />
      </Card>
    </div>
  );
};

export default ResultDisplay;
  