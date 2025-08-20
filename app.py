import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(layout='wide',page_title='StartUp Analysis')
df = pd.read_csv('startup_cleaned.csv')
df['date'] = pd.to_datetime(df['date'],errors='coerce')
df['month'] = df['date'].dt.month
df['year'] = df['date'].dt.year
investor_list = sorted(set([inv.strip() for invs in df['investors'].dropna().str.split(',') for inv in invs if inv.strip()]))
option = st.sidebar.selectbox('Select One',['Overall Analysis','Startup','Investor'])
    
def overall_analysis():
    st.title('Overall Analysis')
    
    total = round(df['amount'].sum())
    total_startups = df['startup'].nunique()
    total_investors = len(investor_list)
    avg_investment = round(df['amount'].mean(), 2)
    max_funding = df['amount'].max()
    funding = df['round'].value_counts()
    
    col1, col2, col3, col4,col5= st.columns(5)
    
    with col1:
        st.metric('Total Funding', f'₹{total:,} Cr')
    
    with col2:
        st.metric('Total Startups', f'{total_startups:,}')
    
    with col3:
        st.metric('Total Investors', f'{total_investors:,}')

    with col4:
        st.metric('Average Investment', f'₹{avg_investment:,} Cr')

    with col5:
        st.metric('Maximum Investment',f'₹{max_funding:,} Cr')
    
    col6,col7 = st.columns(2)
    with col6:
        st.header('MoM graph')
        selected_option = st.selectbox('Select Type',['Total','Count'])
        if selected_option == 'Total':
            temp_df = df.groupby(['year', 'month'])['amount'].sum().reset_index()
        else:
            temp_df = df.groupby(['year', 'month'])['amount'].count().reset_index()

        temp_df = temp_df.sort_values(['year', 'month'])
        temp_df['x_axis'] = temp_df['month'].astype('str') + '-' + temp_df['year'].astype('str')

        fig3, ax3 = plt.subplots(figsize=(8, 5))
        ax3.plot(temp_df['x_axis'], temp_df['amount'], marker='o', linewidth=2, markersize=4)
        ax3.set_xlabel('Month-Year')
        ax3.set_ylabel('Amount (Cr)' if selected_option == 'Total' else 'Count')
        ax3.set_title(f'Month-over-Month {selected_option}')
        
    
        plt.xticks(rotation=45, ha='right')
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        st.pyplot(fig3) 
    with col7:
        st.header('Sector Analysis')
        select = st.selectbox('Select Option',['Count','Total'])
        if select == 'Count':
            temp = df['vertical'].value_counts().head()
        else:
            temp = df.groupby('vertical')['amount'].sum().sort_values(ascending=False).head()
        
        try:
            if not temp.empty:
                fig4, ax4 = plt.subplots(figsize=(6, 4))
                ax4.pie(temp.values, labels=temp.index, autopct="%0.01f%%",
                       textprops={'fontsize': 8})
                ax4.axis('equal')
                plt.tight_layout()
                st.pyplot(fig4)
            else:
                st.info('No sector data available')
        except Exception as e:
            st.error(f'Error creating sector chart: {str(e)}')
    col8,col9 = st.columns(2)
    with col8:
        st.header('Types of funding')
        funding = df['round'].value_counts()
        try:
            if not funding.empty:
                top_funding = funding.head(8)
                fig5, ax5 = plt.subplots(figsize=(6, 4))
                ax5.pie(top_funding.values, labels=top_funding.index, autopct="%0.01f%%", 
                       textprops={'fontsize': 8})
                ax5.axis('equal')
                plt.tight_layout()
                st.pyplot(fig5)
            else:
                st.info('No funding round data available')
        except Exception as e:
            st.error(f'Error creating funding chart: {str(e)}')
    with col9:
        st.header('City wise funding')
        city = df.groupby('city')['amount'].sum()
        try:
            if not city.empty:
                top_cities = city.sort_values(ascending=False).head(10)
                fig6, ax6 = plt.subplots(figsize=(8, 5))
                ax6.plot(range(len(top_cities)), top_cities.values, marker='o', linewidth=2, markersize=4)
                ax6.set_xlabel('Cities')
                ax6.set_ylabel('Amount (Cr)')
                ax6.set_title('Top Cities by Funding')
                
        
                ax6.set_xticks(range(len(top_cities)))
                ax6.set_xticklabels(top_cities.index, rotation=45)
                
                plt.grid(True, alpha=0.3)
                plt.tight_layout()
                st.pyplot(fig6)
            else:
                st.info('No city data available')
        except Exception as e:
            st.error(f'Error creating city chart: {str(e)}')
    col10,col11 = st.columns(2)
    with col10:
        st.header('Top  Startups by Funding')
        top_startup = df.groupby('startup')['amount'].sum().sort_values(ascending=False).head(5)
        
        try:
            if not top_startup.empty:
                fig7, ax7 = plt.subplots(figsize=(8, 5))
                ax7.plot(range(len(top_startup)), top_startup.values, marker='o', linewidth=2, markersize=4)
                ax7.set_xlabel('Startups')
                ax7.set_ylabel('Amount (Cr)')
                ax7.set_title('Top Startups by Funding')
                    
                ax7.set_xticks(range(len(top_startup)))
                ax7.set_xticklabels(top_startup.index, rotation=45)
                    
                plt.grid(True, alpha=0.3)
                plt.tight_layout()
                st.pyplot(fig7)
            else:
                st.info('No startup data available')
        except Exception as e:
            st.error(f'Error creating startup chart: {str(e)}')
    
    with col11:
        st.header('Top Investors by Funding')

        top_investors = df.groupby('investors')['amount'].sum().sort_values(ascending=False).head(5)
        
        try:
            if not top_investors.empty:
                fig8, ax8 = plt.subplots(figsize=(8, 5))
                ax8.plot(range(len(top_investors)), top_investors.values, marker='o', linewidth=2, markersize=4)
                ax8.set_xlabel('Investors')
                ax8.set_ylabel('Amount (Cr)')
                ax8.set_title('Top Investors by Funding')
                    
                # Set x-axis labels
                ax8.set_xticks(range(len(top_investors)))
                ax8.set_xticklabels(top_investors.index, rotation=45)
                    
                plt.grid(True, alpha=0.3)
                plt.tight_layout()
                st.pyplot(fig8)
            else:
                st.info('No investor data available')
        except Exception as e:
            st.error(f'Error creating investor chart: {str(e)}')
            

def load_Startup_details(startup): 
    st.header('StartUp Details')
    
    
    startup_data = df[df['startup'] == startup]
    
    col1, col2 = st.columns(2)
    with col1:   
        st.metric('Company Name', startup)
    with col2:
        industry = startup_data['vertical'].iloc[0]
        st.metric('Industry', industry)

    col3, col4 = st.columns(2)
    with col3:
        subindustry = startup_data['subvertical'].iloc[0]
        st.metric('Sub Industry', subindustry)
    with col4:
        city = startup_data['city'].iloc[0]
        st.metric('City', city)
    
    st.subheader('Funding Round')
    start_up = st.selectbox('Select Option', ['Stage', 'Investor', 'Date'])
    
    if start_up == 'Investor':
        col5, col6 = st.columns(2)
        with col5:
            first_investor = startup_data['investors'].iloc[0]
            st.metric('First Investor', first_investor)
        with col6:
            st.info('Select a different option to see other details')
    elif start_up == 'Stage':
        col5, col6 = st.columns(2) 
        with col5:
            stage = startup_data['round'].iloc[0]
            st.metric('Stage', stage)
        with col6:
            st.info('Select a different option to see other details')
    elif start_up == 'Date':
        col5, col6 = st.columns(2)
        with col5:
            latest_date = startup_data['date'].max()
            latest_date_display = latest_date.strftime('%B %Y') if pd.notnull(latest_date) else 'N/A'
            st.metric('Latest Investment Date', latest_date_display)
        with col6:
            first_date = startup_data['date'].min()
            first_date_display = first_date.strftime('%B %Y') if pd.notnull(first_date) else 'N/A'
            st.metric('First Investment Date', first_date_display)


def load_investor_details(investor):
    st.title(investor)
    last_df = (
        df[df['investors'].str.contains(investor, na=False, regex=False)]
        .sort_values('date', ascending=False)
        .head()[['date','startup','vertical','city','round','amount']]
    )
    st.subheader('Most Recent Investment')
    st.dataframe(last_df)
    
    # Create 2x3 grid layout
    col1, col2 = st.columns(2)
    
    with col1:
        max_series = df[df['investors'].str.contains(investor, na=False, regex=False)].groupby('startup')['amount'].sum().sort_values(ascending=False).head()
        st.subheader('Biggest Investments')
        fig, ax = plt.subplots(figsize=(6, 4))
        ax.bar(max_series.index, max_series.values)
        plt.tight_layout(pad=0.5)
        st.pyplot(fig, use_container_width=True)
    with col2:
        vertical_series = df[df['investors'].str.contains(investor, na=False, regex=False)].groupby('vertical')['amount'].sum().head(10)
        st.subheader('Sectors invested in')
        fig1, ax1 = plt.subplots(figsize=(6, 4))  # height aur width dono badao
        ax1.pie(vertical_series, labels=vertical_series.index, autopct="%0.1f%%", textprops={'fontsize': 10})
        ax1.axis('equal')  # perfect circle
        plt.tight_layout()
        st.pyplot(fig1 , use_container_width=False)  # yaha False rakho to asli figsize ka effect dikhega

    col3, col4 = st.columns(2)
    
    with col3:
        city_series = df[df['investors'].str.contains(investor, na=False, regex=False)].groupby('city')['amount'].sum()
        st.subheader('invested in these City')
        fig2, ax2 = plt.subplots(figsize=(6, 4))
        ax2.pie(city_series,labels=city_series.index,autopct="%0.01f%%")
        ax2.axis('equal')  # keep pie circle perfect
        plt.tight_layout(pad=0.5)
        st.pyplot(fig2, use_container_width=True)
    with col4:
        round_series = df[df['investors'].str.contains(investor, na=False, regex=False)].groupby('round')['amount'].sum()
        st.subheader('Stage')
        fig3, ax3 = plt.subplots(figsize=(6, 4))
        ax3.pie(round_series,labels=round_series.index,autopct="%0.01f%%")
        ax3.axis('equal')
        plt.tight_layout(pad=0.5)
        st.pyplot(fig3, use_container_width=True)
    col5, col6 = st.columns(2)
    with col5:
        year_series = df[df['investors'].str.contains(investor, na=False, regex=False)].groupby('year')['amount'].sum()
        st.subheader('Year on Year Investment')
        fig4, ax4 = plt.subplots(figsize=(6, 4))
        ax4.plot(year_series.index, year_series.values, marker='o')
        ax4.set_xlabel('Year')
        ax4.set_ylabel('Amount')
        plt.tight_layout(pad=0.5)
        st.pyplot(fig4, use_container_width=True)
    with col6:
        st.subheader('Investment Summary')
        total_investment = df[df['investors'].str.contains(investor, na=False, regex=False)]['amount'].sum()
        st.metric("Total Investment", f"₹{total_investment:,.0f} Cr")
if option == 'Overall Analysis':
    overall_analysis()
elif option == 'Startup':
    selected_startup = st.sidebar.selectbox('Select Startup',sorted(df['startup'].unique().tolist()))
    load_Startup_details(selected_startup)

else:
    selected_investor = st.sidebar.selectbox('Select Investor', investor_list)
    btn2 = st.sidebar.button('Find Investor Details')
    if btn2:
        load_investor_details(selected_investor)
    