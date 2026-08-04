def impute_missing_value (ndf):

    import pandas as pd
    import numpy as np
    
    # Taking rows with less than 50 % of missing values
    ndf = ndf[ndf.isna().mean(axis=1)<=0.5]




    # processor_brand
    ndf["processor_brand"] = ndf["processor_brand"].replace("Sanpdragon","Snapdragon")
    ndf["processor_brand"] = ndf["processor_brand"].replace(["SC9863A","(28", "Octa", "Quad","A13"],np.nan)
    mapping = ndf.groupby(["brand","processor_brand"])["processor_brand"].count().groupby("brand").idxmax().str[1] 
    ndf["processor_brand"] = ndf["processor_brand"].fillna(ndf["brand"].map(mapping))
    # Filling them with the most common processor brands
    ndf["processor_brand"] = ndf["processor_brand"].fillna(ndf["processor_brand"].mode()[0])




    #processor_model
    ndf["processor_model"] = ndf["processor_model"].replace(["nm)", "Core", "Core Processor", "Bionic"],np.nan)
    # Create mapping from non-null processor_model values
    mapping1 = (
        ndf.dropna(subset=["processor_model"])
        .groupby(["brand", "processor_brand", "processor_model"])
        .size()
        .groupby(level=[0, 1])
        .idxmax()
        .str[-1]
    )
    # Create a Series for mapping
    mapped = pd.Series(
        pd.MultiIndex.from_frame(ndf[["brand", "processor_brand"]]).map(mapping1),
        index=ndf.index
    )
    # Fill NaNs
    ndf["processor_model"] = ndf["processor_model"].fillna(mapped)
    # there are still a few missing values
    # Filling those missing values with the most occuring processor_model based on processor_brand
    mapping2 =  (
        ndf.dropna(subset=["processor_model"])
       .groupby(["processor_brand","processor_model"])["processor_model"]
       .size()
       .groupby("processor_brand").idxmax().str[-1]
       )
    # Create a Series for mapping
    mapped2 = ndf["processor_brand"].map(mapping2)
    # Fill NaNs
    ndf["processor_model"] = ndf["processor_model"].fillna(mapped2)




    # NOTE- I have created a function to automate repeated tasks of imputing mode at missing values based on brand and model ( line-195 )

    #processor_core
    # Imputing processor core based on the maximum occurance of processor brand and processor model of smartphone brand
    mapping3 = ndf.dropna(subset="processor_core").groupby(["brand","processor_brand","processor_model","processor_core"])["processor_core"].count().groupby(["brand","processor_brand","processor_model"]).idxmax().str[-1]
    ndf["processor_core"] = ndf["processor_core"].fillna(pd.Series(
    pd.MultiIndex.from_frame(ndf[["brand", "processor_brand","processor_model"]]).map(mapping3)
    ))




    #processor_speed
    # Imputing processor speed based on the maximum occurance of processor brand and processor model of smartphone brand  , Since speed is independent of core
    mapping4 = ndf.dropna(subset="processor_speed").groupby(["brand","processor_brand","processor_model","processor_speed"])["processor_speed"].count().groupby(["brand","processor_brand","processor_model"]).idxmax().str[-1]
    ndf["processor_speed"] = ndf["processor_speed"].fillna(pd.Series(
    pd.MultiIndex.from_frame(ndf[["brand", "processor_brand","processor_model"]]).map(mapping4)
    ))
    # since there are still a few missing values when considering brand, processor brand , processor model
    # Filling the rest with only mode speed of processor brand
    mapping5 = ndf.dropna(subset="processor_speed").groupby(["processor_brand","processor_speed"])["processor_speed"].count().groupby(["processor_brand"]).idxmax().str[-1]
    ndf["processor_speed"] = ndf["processor_speed"].fillna(ndf["processor_brand"].map(mapping5))


    # storage
    # Filling storage NaNs with most frequent storage data based on the smartphone brand
    mapping6 = ndf.dropna(subset="storage").groupby(["brand","storage"])["storage"].count().groupby("brand").idxmax().str[-1]
    ndf["storage"]=ndf["storage"].fillna(ndf["brand"].map(mapping6))





    # mah
    mapping7 = ndf.dropna(subset="mAh").groupby(["brand","mAh"])["mAh"].count().groupby("brand").idxmax().str[-1]
    ndf["mAh"] = ndf["mAh"].fillna(ndf["brand"].map(mapping7))





    #watt
    # Filling the watt values based on the frequently occuring via brand
    mapping8 = ndf.dropna(subset="watt").groupby(["brand","watt"])["watt"].count().groupby("brand").idxmax().str[-1]
    ndf["watt"] = ndf["watt"].fillna(ndf["brand"].map(mapping8))
    # From the intial 208 NaNs , there are 20 missing values now
    # It is mainly because the brands do not have watt data in any of its models
    # Therefore imputing the mode of watt
    from sklearn.impute import SimpleImputer
    imputer = SimpleImputer(strategy="most_frequent")
    ndf["watt"] = imputer.fit_transform(ndf[["watt"]])



    # fast_charging
    ndf["fast_charging"] = ndf["fast_charging"].replace(np.nan,"no")



    # display_refresh_rate
    # Filling display rate according to the phone brand
    mapping9 = ndf.dropna(subset="display_refresh_rate").groupby(["brand","display_refresh_rate"])["display_refresh_rate"].count().groupby("brand").idxmax().str[-1]
    ndf["display_refresh_rate"] = ndf["display_refresh_rate"].fillna(ndf["brand"].map(mapping9))
    # There are 36 missing values 
    # filling them with the most occuring value 
    ndf["display_refresh_rate"] = ndf["display_refresh_rate"].replace(np.nan,ndf["display_refresh_rate"].mode()[0])




    # display_inches
    # filling the missing values of inches with the most common diplay inches size from apple
    # since all the NaNs are from Apple
    ndf["display_inches"] = ndf["display_inches"].replace(np.nan, ndf[ndf["brand"]=="Apple"].display_inches.mode()[0])





    # pixels
    # filling the missing values of pixels with the most common diplay pixels size from apple
    ndf["pixels"] = ndf["pixels"].replace(np.nan, ndf[ndf["brand"]=="Apple"].pixels.mode()[0])





    # display_style
    # Filling the display style based on the brand and its model 
    mapping10 = ndf.dropna(subset="display_style").groupby(["brand","model","display_style"])["display_style"].count().groupby(["brand","model"]).idxmax().str[-1]
    ndf["display_style"] = ndf["display_style"].fillna(ndf[["brand","model"]].apply(tuple, axis=1).map(mapping10))
    # Seems like the brand and model combo both results in NaN for display style
    mapping11 = ndf.dropna(subset="display_style").groupby(["brand","display_style"])["display_style"].count().groupby("brand").idxmax().str[-1]
    ndf["display_style"] = ndf["display_style"].fillna(ndf["brand"].map(mapping11))
    # Filling them with the most frequent display style
    ndf["display_style"] = ndf["display_style"].replace(np.nan,ndf["display_style"].mode()[0])




    # rear_camera_mp
    # Most of the missing values are in apple
    # Filling them with the most frequent occuring values in apple
    ndf["rear_camera_mp"] = ndf["rear_camera_mp"].replace(np.nan,ndf[ndf["brand"]=="Apple"].rear_camera_mp.mode()[0])







    # number_of_cameras
    # Filling the missing values with most frequent number of cameras according to the brand and model combination
    mapping12 = ndf.dropna(subset="number_of_cameras").groupby(["brand","model","number_of_cameras"])["number_of_cameras"].count().groupby(["brand","model",]).idxmax().str[-1]
    ndf["number_of_cameras"] = ndf["number_of_cameras"].fillna(ndf[["brand","model"]].apply(tuple,axis=1).map(mapping12))
    # There are still a few missing values 
    # Filling them with most frequent values according to the brand 
    mapping13 = ndf.dropna(subset="number_of_cameras").groupby(["brand","number_of_cameras"])["number_of_cameras"].count().groupby(["brand"]).idxmax().str[-1]
    ndf["number_of_cameras"] = ndf["number_of_cameras"].fillna(ndf["brand"].map(mapping13))








    # front_camera_mp
    # Filling the missing values with most frequent number of cameras according to the brand and model combination
    mapping14 = ndf.dropna(subset="front_camera_mp").groupby(["brand","model","front_camera_mp"])["front_camera_mp"].count().groupby(["brand","model",]).idxmax().str[-1]
    ndf["front_camera_mp"] = ndf["front_camera_mp"].fillna(ndf[["brand","model"]].apply(tuple,axis=1).map(mapping14))
    # Seems like there is no change in the result
    # Using only brand to fill NaN with mode
    mapping15 = ndf.dropna(subset="front_camera_mp").groupby(["brand","front_camera_mp"])["front_camera_mp"].count().groupby(["brand"]).idxmax().str[-1]
    ndf["front_camera_mp"] = ndf["front_camera_mp"].fillna(ndf["brand"].map(mapping15))
    ndf["front_camera_mp"] =ndf["front_camera_mp"].astype("float")







    # max_card_storage
    # Filling the missing values with most frequent number of cameras according to the brand and model combination
    mapping16 = ndf.dropna(subset="max_card_storage").groupby(["brand","model","max_card_storage"])["max_card_storage"].count().groupby(["brand","model",]).idxmax().str[-1]
    ndf["max_card_storage"] = ndf["max_card_storage"].fillna(ndf[["brand","model"]].apply(tuple,axis=1).map(mapping16))
    # Using only brand to fill NaN with mode
    mapping17 = ndf.dropna(subset="max_card_storage").groupby(["brand","max_card_storage"])["max_card_storage"].count().groupby(["brand"]).idxmax().str[-1]
    ndf["max_card_storage"] = ndf["max_card_storage"].fillna(ndf["brand"].map(mapping17))
    # There are still a few missing values 
    # Filling them with most frequent values according to the brand 
    mapping17 = ndf.dropna(subset="max_card_storage").groupby(["brand","max_card_storage"])["max_card_storage"].count().groupby(["brand"]).idxmax().str[-1]
    ndf["max_card_storage"] = ndf["max_card_storage"].fillna(ndf["brand"].map(mapping17))
    # There are still a few missing values 
    # Filling them with most frequent values according to the mode 
    ndf["max_card_storage"] = ndf["max_card_storage"].replace(np.nan,ndf["max_card_storage"].mode()[0])



    # Created a function to automate repeated tasks

    def brand_model (column_name):
        # Filling the missing values with most frequent number of cameras according to the brand and model combination
        mappingA = ndf.dropna(subset=column_name).groupby(["brand","model",column_name])[column_name].count().groupby(["brand","model",]).idxmax().str[-1]
        ndf[column_name] = ndf[column_name].fillna(ndf[["brand","model"]].apply(tuple,axis=1).map(mappingA))
        
        x=ndf[column_name].isna().sum()

        # Using only brand to fill NaN with mode
        if x!=0:
            mappingB = ndf.dropna(subset=column_name).groupby(["brand",column_name])[column_name].count().groupby(["brand"]).idxmax().str[-1]
            ndf[column_name] = ndf[column_name].fillna(ndf["brand"].map(mappingB))
            
            y=ndf[column_name].isna().sum()
            # If there are still a few missing values 
            # Filling them with most frequent values according to the mode 
            if y!=0:
                ndf[column_name] = ndf[column_name].replace(np.nan,ndf[column_name].mode()[0])
            



    # os_name
    brand_model ("os_name")



    # os_version
    brand_model ("os_version")



    
    # NOTE- Using ML - Random Forest Regression to impute missing values in rating
    
    # ratings
    # Based on numerical columns, rating will be decided
    num_df = ndf.select_dtypes(include="number")
    # Taking numerical columns with no NaN values
    num_df = num_df[num_df.isna().mean(axis=1)==0]
    # Training model on this complete dataset (no nans)
    # Seperating the features and target variable
    x = num_df.drop("rating",axis=1)
    y = num_df["rating"]
    # spliting data into train and test set
    from sklearn.model_selection import train_test_split
    xtrain,xtest, ytrain,ytest = train_test_split(x,y, random_state=42)
    # Traininmg the model 
    from sklearn.ensemble import RandomForestRegressor
    model = RandomForestRegressor(random_state=42, max_depth=None, max_features="sqrt", bootstrap=True, n_estimators=200)
    model.fit(xtrain,ytrain)
    # Using Rnadom forest prediction to fill missing values
    # Extracting list of rows that has NaN in rating
    predicting_rating = ndf.select_dtypes(include="number")[ndf.select_dtypes(include="number").rating.isna()]
    predicting_rating = predicting_rating.drop("rating" ,axis=1)
    predicted_rating = model.predict(predicting_rating)
    predicted_rating = pd.DataFrame(model.predict(predicting_rating),columns=["rating"],index=predicting_rating.index)
    ndf["rating"] = ndf["rating"].combine_first(predicted_rating["rating"])


    return ndf