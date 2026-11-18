import pandas as pd
from src.shared import setup_models, get_response
from dotenv import load_dotenv
from langchain.prompts.chat import (
    ChatPromptTemplate,
    HumanMessagePromptTemplate,
    SystemMessagePromptTemplate,
)
from tqdm import tqdm


load_dotenv()

models = setup_models()

DATA_FOLDER = "../../datasets"
data = pd.read_csv(f"{DATA_FOLDER}/Flakify_IDoFT_dataset.csv")


data = data[
    ~data["method_name"].isin(
        [
            "alsoHonorsGeneratorsApartFromFixedSet",
            "testBeanConversion",
            "TestAmazonPayDetailsSerialization",
            "test_dupType2",
            "test_7",
            "keywordNames",
            "roundtrip353",
            "test_cast_to_Timestamp_1970_01_01_00_00_00",
        ]
    )
]
data = data[
    ~((data["class_name"] == "Issue1177_1") & (data["method_name"] == "test_for_issue"))
]
data = data[
    ~(
        (data["class_name"] == "ConsulRegistryTest")
        & (data["method_name"] == "discoverService")
    )
]
data = data[
    ~(
        (data["class_name"] == "SamplingButAlsoIncludingAGivenSetTest")
        & (data["method_name"] == "primitiveDoubles")
    )
]
data = data[
    ~(
        (data["class_name"] == "PortalRegistryTest")
        & (data["method_name"] == "discoverService")
    )
]

print(len(data), ": Length of the data")

human_template = """{text}"""
human_message_prompt = HumanMessagePromptTemplate.from_template(human_template)
prompts = {
    "zero-shot": """
            You are an expert software engineer. \n
            The <CODE> segment contains an existing test. \n
            Classify the test as either flaky or not. \n\n
            In your response, only include the following labels, refrain from using any natural language. \n
            0: the test is not flaky \n
            1: the test is flaky \n
            """,
    "zeroshot-think": """
        Role: Expert software engineer. \n\n
        Instructions: \n
            1. Analyze the <CODE> segment containing an existing test. \n
            2. Think about ways to improve the test or to fix existing issues of the test code. \n
            3. Classify the test as either flaky or not based on your thoughts on existing issues. \n
            4. In your response, only include the following labels, refrain from using any natural language. \n
                0: the test is not flaky \n
                1: the test is flaky
        """,
    "few-shot-cot": """{% raw %}
    Role: Expert Software Engineer. \n\n
    Task: Classify the provided test as flaky or not. \n\n
    Instructions: \n
        1. Analyze the <CODE> segment, which contains an existing test. \n
        2. Think about ways to improve the test or to fix existing issues of the test code. \n
        3. Follow the reasoning style shown in the examples to identify potential sources of flakiness. Think step by step. \n
        4. Classify the test as either flaky or not based on your thoughts on existing issues. \n
        5. In your response, only include the following labels, refrain from using any natural language. \n
            0: the test is not flaky \n
            1: the test is flaky \n\n
    Examples: \n
        <EXAMPLE_CODE> \n
        @Test public void alsoHonorsGeneratorsApartFromFixedSet() throws Exception { \n
            assertThat(testResult(AlsoHonorsGenerators.class),isSuccessful()); \n
            assertEquals(defaultPropertyTrialCount(),AlsoHonorsGenerators.iterations); \n
            assertEquals(new HashSet<>(asList(1,2,3)),new HashSet<>(AlsoHonorsGenerators.values.subList(0,3))); \n
            assertEquals(new HashSet<>(asList(4,5)),new HashSet<>(AlsoHonorsGenerators.values.subList(3,AlsoHonorsGenerators.values.size()))); \n
        } \n
        </EXAMPLE_CODE> \n
        <THOUGHTS> \n
            - This test checks whether the AlsoHonorsGenerators class can be executed successfully and verifies whether the expected number of iterations is as expected and that the generated values include the numbers {1,2,3,4,5}. \n
            - The test uses the state of the object AlsoHonorsGenerators, but fails to reset it at the end of the test code. \n
            - This may lead to flakiness. Therefore, I consider it flaky. \n
        </THOUGHTS> \n
        <ANSWER> \n
            1 \n
        </ANSWER> \n
        <EXAMPLE_CODE> \n
        @Test void testBeanConversion(){ \n
            SimplePojo pojo=new SimplePojo(); \n
            String s=JsonUtils.toJson(pojo); \n
            assertEquals(""{\""bar\"":0,\""foo\"":null}"",s); \n
            Map<String,Object> map=Json.of(pojo).asMap(); \n
            Match.that(map).isEqualTo(""{ foo: null, bar: 0 }""); \n
        } \n
        </EXAMPLE_CODE> \n
        <THOUGHTS> \n
            - This test first initializes a SimplePojo object and then checks its state by comparing its stringified version with a string. \n
            - The test compares the stringified version of an object, which does not guarantee an order, with a hardcoded string. \n
            - This may lead to flakiness. Therefore, I consider it flaky. \n
        </THOUGHTS> \n
        <ANSWER> \n
            1 \n
        </ANSWER> \n
        <EXAMPLE_CODE> \n
        public void test_for_issue() throws Exception { \n
            String text=""{\""a\"":{\""x\"":\""y\""},\""b\"":{\""x\"":\""y\""}}""; \n
            Map<String,Model> jsonObject=JSONObject.parseObject(text,new TypeReference<Map<String,Model>>(){}); \n
            System.out.println(JSON.toJSONString(jsonObject)); \n
            String jsonpath=""$..x""; \n
            String value=""y2""; \n
            JSONPath.set(jsonObject,jsonpath,value); \n
            assertEquals(""{\""a\"":{\""x\"":\""y2\""},\""b\"":{\""x\"":\""y2\""}}"",JSON.toJSONString(jsonObject)); \n
        } \n
        </EXAMPLE_CODE> \n
        <THOUGHTS> \n
            - This test verifies that the JSONPath.set method can correctly update all values matching the JSONPath expression $..x in a nested JSON structure, replacing each "x" field's value with "y2" and ensuring the updated JSON matches the expected output. \n
            - The test compares the stringified version of a JSON, which does not guarantee an order, with a hardcoded string. \n
            - This may lead to flakiness. Therefore, I consider it flaky. \n
        </THOUGHTS> \n
        <ANSWER> \n
            1 \n
        </ANSWER> \n
        <EXAMPLE_CODE> \n
        @Test public void TestAmazonPayDetailsSerialization() throws JsonProcessingException { \n
            String expectedJson=""{\""amount\"":{\""value\"":1000,\""currency\"":\""USD\""},\""merchantAccount\"":\""MagentoMerchantTest\"",\""paymentMethod\"":{\""amazonPayToken\"":\""amazonpaytoken\"",\""checkoutSessionId\"":\""checkoutsessionid\"",\""type\"":\""amazonpay\""},\""reference\"":\""Your order number\"",\""returnUrl\"":\""https://your-company.com/...\"",\""applicationInfo\"":{\""adyenLibrary\"":{\""name\"":\""adyen-java-api-library\"",\""version\"":\"" + LIB_VERSION + ""\""}}}""; \n
            AmazonPayDetails amazonPayDetails=new AmazonPayDetails(); \n
            amazonPayDetails.setAmazonPayToken(""amazonpaytoken""); \n
            amazonPayDetails.setCheckoutSessionId(""checkoutsessionid""); \n
            PaymentsRequest paymentsRequest=createPaymentsCheckoutRequest(); \n
            paymentsRequest.setPaymentMethod(amazonPayDetails); \n
            String gson=GSON.toJson(paymentsRequest); \n
            assertJsonStringEquals(expectedJson,gson); \n
            String jackson=OBJECT_MAPPER.writeValueAsString(paymentsRequest); \n
            assertJsonStringEquals(expectedJson,jackson); \n
        } \n
        </EXAMPLE_CODE> \n
        <THOUGHTS> \n
            - This test serializes a PaymentsRequest object using GSON / jackson and checks whether the resulting serialization matches an expected string using assertJsonStringEquals. \n
            - AssertJsonStringEquals correctly checks the serialization without any issues due to the unordered nature of JSON's keys. \n
            - Therefore, I do not consider the test flaky. \n
        </THOUGHTS> \n
        <ANSWER> \n
            0 \n
        </ANSWER> \n
        <EXAMPLE_CODE> \n
        public void test_dupType2() throws Exception { \n
            DianDianCart cart=new DianDianCart(); \n
            cart.setId(1001); \n
            LinkedHashMap<String,HashMap<String,Object>> cartMap=new LinkedHashMap<String,HashMap<String,Object>>(); \n
            HashMap<String,Object> obj=new LinkedHashMap<String,Object>(); \n
            obj.put(""id"",1001); \n
            obj.put(JSON.DEFAULT_TYPE_KEY,""com.alibaba.json.bvt.writeClassName.WriteDuplicateType$DianDianCart""); \n
            cartMap.put(""1001"",obj); \n
            String text1=JSON.toJSONString(cartMap,SerializerFeature.WriteClassName); \n
            Assert.assertEquals(""{\""@type\"":\""java.util.LinkedHashMap\"",\""1001\"":{\""id\"":1001,\""@type\"":\""com.alibaba.json.bvt.writeClassName.WriteDuplicateType$DianDianCart\""}}"",text1); \n
        } \n
        </EXAMPLE_CODE> \n
        <THOUGHTS> \n
            - This test verifies that serializing a LinkedHashMap containing a DianDianCart object produces an expected JSON string. \n
            - The test correctly wraps the object with a LinkedHashMap, thus guaranteeing an order for the serialization. \n
            - Therefore, I do not consider the test flaky. \n
        </THOUGHTS> \n
        <ANSWER> \n
            0 \n
        </ANSWER> \n
        <EXAMPLE_CODE> \n
        @Test public void primitiveDoubles() throws Exception { \n
            assertThat(testResult(PrimitiveDoubles.class),isSuccessful()); \n
            assertEquals(defaultPropertyTrialCount(),PrimitiveDoubles.iterations); \n
            assertEquals(new HashSet<>(asList(3.2,-4D)),new HashSet<>(PrimitiveDoubles.values.subList(0,2))); \n
            PrimitiveDoubles.iterations=0; \n
        } \n
        </EXAMPLE_CODE> \n
        <THOUGHTS> \n
            - This test verifies that running the testResult function on the PrimitiveDoubles class completes successfully and then checks whether it produces the expected number of iterations and that the generated values match an expected set. \n
            - Finally, the test resets the global state of the PrimitiveDoubles object by resetting the iterations value to zero. \n
            - Therefore, I do not consider the test flaky. \n
        </THOUGHTS> \n
        <ANSWER> \n
            0 \n
        </ANSWER> \n
    {% endraw %}
    """,
}


for i in range(3):
    for prompt in prompts.items():
        results = pd.DataFrame()
        system_role = prompt[1]
        system_message_prompt = SystemMessagePromptTemplate.from_template(
            system_role, template_format="jinja2"
        )
        chat_prompt = ChatPromptTemplate.from_messages(
            [system_message_prompt, human_message_prompt]
        )

        chain = chat_prompt | models[0]["model"]

        for index, row in tqdm(data.iterrows(), total=len(data)):
            code = row["full_code"]
            label = row["flaky"]

            human_prompt = f"""
            <CODE>
            {code}
            </CODE>
            """
            try:
                response = get_response(chain, human_prompt)
            except Exception as e:
                print("Error: ", e)
                print("Index: ", index)
                continue
            result = pd.DataFrame(
                {
                    "response": [response.content],
                    "label": [label],
                    "test_name": [row["class_name"] + "::" + row["method_name"]],
                }
            )
            results = pd.concat([results, result])

        results.to_csv(
            f"results/flakyfix-binary-result-{prompt[0]}_{i}.csv", index=False
        )
