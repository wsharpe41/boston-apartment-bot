from websites import apt, fb, craigslist, zillow
import argparse
from datetime import datetime


def main(args):
    print(f"Budget: {args.budget}, ZIP: {args.zip_code}, Radius: {args.search_radius} miles, Bedrooms: {args.bedrooms}, "
          f"Bathrooms: {args.bathrooms}, Move-in: {args.move_in_date}")
    
    print("-----Searching Craigslist-----")
    cl_scraper = craigslist.CraigslistScraper(**vars(args))
    cl_listings = cl_scraper.run()
    print(f"Len of listings on craigslist {len(cl_listings)}")

def get_input_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("--budget", type=int, required=True, help="max amount you want to spend (total)")
    parser.add_argument("--zip_code", type=str, required=True, help="zip code to center your search around")
    parser.add_argument("--search_radius", type=float,default=5, help="search radius in miles")
    parser.add_argument("--natural_language", type=str, default="", help="natural language prompt to search if desired")
    parser.add_argument("--bedrooms", type=int, default=1, help="minimum number of bedrooms")
    parser.add_argument("--bathrooms", type=int, default=1, help="minimum number of bathrooms")
    parser.add_argument("--move_in_date", type=datetime.fromisoformat, required=True, help="earliest move-in date in YYYYY-MM-DD format (e.g. 2025-06-01)")
    return parser.parse_args()

if __name__ == "__main__":
    args = get_input_args()
    main(args)
