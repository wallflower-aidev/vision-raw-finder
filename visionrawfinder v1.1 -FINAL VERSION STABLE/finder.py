import os
import shutil
import csv
import time


def find_matching_raws(
    jpg_folder,
    raw_folder,
    output_folder,
    progress_callback,
    status_callback,
    stats_callback,
    details_callback,
    missing_callback
):

    start_time = time.time()


    # JPG list

    jpg_names = {

        os.path.splitext(file)[0]

        for file in os.listdir(jpg_folder)

        if file.lower().endswith(
            (".jpg", ".jpeg")
        )

    }



    raw_dict = {}

    raw_files = []


    # RAW scan

    for root, _, files in os.walk(raw_folder):

        for file in files:

            if file.lower().endswith(".arw"):

                name = os.path.splitext(file)[0]

                raw_dict[name] = os.path.join(
                    root,
                    file
                )

                raw_files.append(file)



    total_raw = len(raw_files)

    total_jpg = len(jpg_names)



    os.makedirs(
        output_folder,
        exist_ok=True
    )



    scanned = 0

    matched = 0

    copied = 0

    missing = []



    stats_callback(
        total_jpg,
        scanned,
        matched,
        copied
    )


    details_callback(
        0,
        total_raw
    )



    # Matching process

    for index, name in enumerate(
        raw_dict,
        start=1
    ):


        scanned += 1


        status_callback(
            f"Scanning RAW : {name}.ARW"
        )



        if name in jpg_names:


            matched += 1


            shutil.copy2(

                raw_dict[name],

                os.path.join(
                    output_folder,
                    os.path.basename(
                        raw_dict[name]
                    )
                )

            )


            copied += 1



        percent = (

            int(index * 100 / total_raw)

            if total_raw

            else 100

        )


        progress_callback(
            percent
        )


        details_callback(
            scanned,
            total_raw
        )


        stats_callback(

            total_jpg,

            scanned,

            matched,

            copied

        )



    # Missing RAW

    for jpg in sorted(jpg_names):

        if jpg not in raw_dict:

            missing.append(jpg)



    # Send missing list to UI

    missing_callback(
        missing
    )



    # CSV Report

    report = os.path.join(

        output_folder,

        "Missing_RAW_Report.csv"

    )


    with open(

        report,

        "w",

        newline="",

        encoding="utf-8"

    ) as f:


        writer = csv.writer(f)


        writer.writerow(
            [
                "Missing RAW"
            ]
        )


        for item in missing:

            writer.writerow(
                [
                    item
                ]
            )



    total_time = round(
        time.time() - start_time,
        2
    )


    status_callback(

        f"Completed in {total_time} seconds"

    )


    return copied, len(missing)