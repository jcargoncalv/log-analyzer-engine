from classes.pipeline import Pipeline

def main():

    input = "data/sample.log"
    output = "output/report.json"

    pipeline = Pipeline()

    try:
        pipeline.run(input, output)
    except:
        print ("An error has occurred.")
    else:
        print("Analysis complete. Report saved to output/report.json")

if __name__ == "__main__":
    main()