import pandas as pd
import numpy as np

def shift_misaligned_data(df):
    # Map the columns to their target identification tokens (lowercased for robust matching)
    column_tokens = {
        "processor": ["processor","Processor"],
        "ram": ["inbuilt"],
        "battery": ["mah"],
        "display": ["inches"],
        "camera": ["camera", "mp"],
        "card": ["card"],
        "os": ["os", "v"],
    }

    # Get the list of columns to process based on your table
    cols = [c for c in df.columns if c in column_tokens]
    num_cols = len(cols)

    # Work row by row to prevent cascading side-effects during shifts
    for idx in df.index:
        for i, col in enumerate(cols):
            val = str(df.at[idx, col]).lower()
            tokens = column_tokens[col]

            # Check if the correct token is NOT present in the current column
            if not any(token in val for token in tokens):

                # Lookahead/Lookbehind offsets ordered by priority: -1, -2, +1, +2
                offsets = [-1, -2, 1, 2]
                shifted = False

                for offset in offsets:
                    neighbor_idx = i + offset

                    # Ensure the neighbor column index is within valid bounds
                    if 0 <= neighbor_idx < num_cols:
                        neighbor_col = cols[neighbor_idx]
                        neighbor_val = str(df.at[idx, neighbor_col]).lower()

                        # Check if the target token is hiding in this neighbor column
                        if any(token in neighbor_val for token in tokens):
                            # Move the value to the current column
                            df.at[idx, col] = df.at[idx, neighbor_col]

                            # Replace the neighbor's value with NaN
                            df.at[idx, neighbor_col] = np.nan

                            shifted = True
                            break  # Stop checking other offsets once matched

                # If not found in -1, -2, +1, +2, keep the value as it is
                if not shifted:
                    df.at[idx, col] = np.nan

    return df


#Creating a function to get brand and model
def brand_and_model_name(df):
    
    # brand
    brand = df["model"].str.split(" ").str[0]
    brand = brand.to_frame(name="brand")
    
    #model
    model = (
        df["model"].str.split(" ").str[1:].str.join(" ")   
        .str.split("(", n=1).str[0]     
        .str.replace("5G", "")
        )
    model = model.to_frame()
    
    # Converting it into a dataframe
    return(pd.concat([brand,model], axis=1))


#Creating a function for Price
def price (df):
    price = (
        df["price"].str.replace("₹", "")
        .str.replace("," , "")
        ).astype(float)

    price = price.to_frame()
    return(price)

# Creating a function for rating
def rating (df):
    rating = (df["rating"]/10).astype(float)
    rating = rating.to_frame()
    return(rating)

#Creating a function for number of SIMS , NFC , IR Blaster
def number_of_sim_NFC_IRblaster (df):
 
    # No of SIM
    number_of_sims = df["sim"].str.split(",").str[0]
    number_of_sims = number_of_sims.map({
        "Dual Sim": 2,
        "Single Sim": 1
    })
    number_of_sims = number_of_sims.to_frame(name="number_of_sims")
    number_of_sims
    
    # NFC
    nfc = df["sim"].apply (lambda x : "yes" if "NFC" in x else "no")
    nfc = nfc.to_frame(name="nfc")
    
    # IR Blaster
    IR_Blaster = df["sim"].apply (lambda x : "yes" if "IR Blaster" in x else "no")
    IR_Blaster = IR_Blaster.to_frame(name="IR_Blaster")
    
    return(pd.concat ([number_of_sims, nfc, IR_Blaster], axis=1) )


# Creating a function for processor brand , processor model , processor core , processor speed
def processor_brand_model_core_speed(df):

    # Brand
    processor_brand =   ( 
                    df["processor"].str.strip().str.split(",").str[0]
                    .str.split(" ").str[0]
                    )
    processor_brand = processor_brand.to_frame(name="processor_brand")
    
    # Model
    processor_model =   ( 
                    df["processor"].str.strip().str.split(",").str[0]
                    .str.split(" ",n=1).str[1]
                    )
    processor_model = processor_model.to_frame(name="processor_model")
    
    # Core
    processor_core = df["processor"].str.strip().str.extract(r'(\b\w+\s+Core\b)', expand=False)
    processor_core = processor_core.map(
                    {'Octa Core':8,
                     'Hexa Core':6,
                     'Quad Core':4,
                     'Dual Core':2,
                     'Single Core':1
                    })
    processor_core = processor_core.to_frame(name="processor_core")
    
    # processor speed
    processor_speed = ( df["processor"].str.strip().str.split(",").str[2].str.strip()
                    .str.split().str[0]
                  ).astype(float)
    processor_speed = processor_speed.to_frame(name="processor_speed")
    
    
    return(pd.concat ([processor_brand , processor_model , processor_core , processor_speed], axis=1) )


# Creating a function for ram and storage
def ram_and_storage(df):

    # RAM
    ram = df["ram"].str.split().str[0].astype(float)
    ram = ram.to_frame(name="ram")

    # Storage
    storage=(
        df["ram"].str.split(",").str[1] 
        .str.strip() 
        .str.replace("\u2009"," ")
        .str.split().str[0]
        ).astype(float)
    storage = storage.to_frame(name="storage")
    
    return(pd.concat ([ram , storage], axis=1) )


# Creating a function for mAh, Watt and Fast Charging
def battery_mAh_watt_Fast_Charging(df):

    # mAh
    mAh = df["battery"].str.extract(r'(\d+)\s*mAh',expand=False).astype(float)
    mAh = mAh.to_frame(name="mAh")

    # Watt
    watt = df["battery"].str.extract(r'(\d+)\s*W\b',expand=False).astype(float)
    watt = watt.to_frame(name="watt")

    # Fast Charging                     
    fast_charging = df["battery"].apply(lambda x: "yes" if isinstance(x,str) and "Fast Charging" in x else np.nan)
    fast_charging = fast_charging.to_frame(name="fast_charging")
    
    return(pd.concat([mAh, watt, fast_charging], axis=1))


# Creating a function for inches, resolution, refresh rate Hz, style
def display_inches_resolution_refresh_rate_and_style(df):

    # Display inches
    display_inches = df["display"].str.split(",").str[0].str.rstrip("inches").astype(float)
    display_inches = display_inches.to_frame(name="display_inches")

    # Pixels
    pixels = (
         df["display"].str.split(",").str[1]
         .str.extract(r'(\d+\s*x\s\d+)\b' ,expand= False)
         )
    pixels = pixels.to_frame(name="pixels")

    # Refresh rate HZ
    display_refresh_rate = df["display"].str.extract(r'(\d+)\s*Hz' , expand = False).astype(float)
    display_refresh_rate = display_refresh_rate.to_frame(name="display_refresh_rate")

    # Style
    display_style = df["display"].str.extract(r'with\s*(.*)', expand = False)
    display_style = display_style.to_frame(name="display_style")

    
    return(pd.concat([display_inches, pixels, display_refresh_rate,display_style], axis=1))



# Creating a function for Rear camera (sum), Number of cameras, Front camera
def Camera_Rear_Front_and_No (df):

    # Rear Camera (sum)
    rear_camera = (
                    df["camera"].str.extract(r'(.*)\sRear' , expand = False)
                    .str.findall(r'(\d+)')  .apply(lambda x: sum([int(y) for y in x]) if isinstance(x,list) else np.nan)
                    ).astype(float)
    rear_camera = rear_camera.to_frame(name="rear_camera_mp")

    # Number of cameras
    number_of_cameras = df["camera"].str.extract(r'(\w+)\sRear', expand=False)
   
    
    no_of_cam=[]
    for i in number_of_cameras:
        
        if i=="Triple":
            no_of_cam.append(3)
        elif i=="Dual":
            no_of_cam.append(2)
        elif i=="MP":
            no_of_cam.append(1)
        elif i=="Penta":
            no_of_cam.append(5)
        elif i=="Quad":
            no_of_cam.append(4)
        elif pd.isna(i):
            no_of_cam.append(np.nan)

    number_of_cameras = pd.Series(no_of_cam)
    number_of_cameras = number_of_cameras.to_frame(name="number_of_cameras")

    # Front Camera
    front_camera = df["camera"].str.extract(r'(\d+)\s*MP\s*Front',expand = False).astype(float)
    front_camera = front_camera.to_frame(name="front_camera_mp")

    return (pd.concat([rear_camera,number_of_cameras,front_camera], axis=1))
    
    
# Creating a Function for Memory card and Max storage
def  Memory_card_and_Max_storage(df):
    
    # Memorycard supported
    Memorycard_supported = df["card"].apply(lambda x: "no" if isinstance(x, str) and "Not Supported" in x else "yes")
    Memorycard_supported = Memorycard_supported.to_frame(name="Memorycard_supported")

    # Max card storage
    max_card_storage =  (
                    df["card"].str.extract(r'upto\s*(\d+)\b', expand=False).astype(float)
                    .apply(lambda x: x*1000 if  x == 1 or x == 2  else x)
                    ).astype(float)
    max_card_storage = max_card_storage.to_frame(name="max_card_storage")

    return(pd.concat([Memorycard_supported,max_card_storage], axis= 1))

# Creating a Function for Operating System name and Version
def operating_system_name_and_Version (df):
    
    # Os Name
    os_name = df["os"].str.split().str[0]
    os_name = os_name.to_frame(name="os_name")

    # Os version
    os_version = df["os"].str.extract(r'v\s*(\d+)', expand=False).astype(float)
    os_version = os_version.to_frame(name= "os_version" )

    return(pd.concat([os_name,os_version], axis=1))



# Creating a function to delete feature phones and ipod based on the display size and battery capacity
def remove_feature_phones_and_ipod (data) :
    x = data[(data["display_inches"]<4) & (data["mAh"]<=3000)]
    y = data[data["model"].str.contains("iPod|Flip", case=False, na=False)]
    z = data.drop(x.index.union(y.index))
    return(z)





###  Creating a final Data Cleaning Function (Integration)
def clean_dataset(df):
    df = shift_misaligned_data(df)
    df = df.drop_duplicates()
    return ( remove_feature_phones_and_ipod( pd.concat([brand_and_model_name(df), price (df), rating (df), number_of_sim_NFC_IRblaster (df),processor_brand_model_core_speed(df), ram_and_storage(df), battery_mAh_watt_Fast_Charging(df), display_inches_resolution_refresh_rate_and_style(df), Camera_Rear_Front_and_No (df), Memory_card_and_Max_storage(df), operating_system_name_and_Version (df) ],axis=1)))





