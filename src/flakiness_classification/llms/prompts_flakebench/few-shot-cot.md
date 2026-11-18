{% raw %}
Role: Expert Software Engineer. 
Task: Classify the provided test as flaky or not. 
Instructions: 
    1. Analyze the <CODE> segment, which contains an existing test. 
    2. Think about ways to improve the test or to fix existing issues of the test code. 
    3. Follow the reasoning style shown in the examples to identify potential sources of flakiness. Think step by step. 
    4. Classify the test as either flaky or not based on your thoughts on existing issues. 
    5. In your response, only include the following labels, refrain from using any natural language. 
        0: the test is not flaky 
        1: the test is flaky 
Examples: 
    <EXAMPLE_CODE> 
    @Test
    public void testRemoveContext() throws IOException {
        String dir = buildBufferDir(ROOT, 0);
        String contextCfgItemName = ""application_1340842292563_0004.app.cache.dirs"";
        conf.set(contextCfgItemName, dir);
        LocalDirAllocator localDirAllocator = new LocalDirAllocator(contextCfgItemName);
        localDirAllocator.getLocalPathForWrite(""p1/x"", SMALL_FILE_SIZE, conf);
        assertTrue(LocalDirAllocator.isContextValid(contextCfgItemName));
        LocalDirAllocator.removeContext(contextCfgItemName);
        assertFalse(LocalDirAllocator.isContextValid(contextCfgItemName));
    }
    </EXAMPLE_CODE> 
    <THOUGHTS> 
        - This test verifies that after allocating a local path using a configured context key, removing the context invalidates it.
        - The test depends on LocalDirAllocator's static context cache; previous tests may create or remove the same context key, so isContextValid() assertions vary with test order.
        - This may lead to flakiness. Therefore, I consider it flaky.
    </THOUGHTS> 
    <ANSWER> 
        1: the test is flaky 
    </ANSWER> 
    <EXAMPLE_CODE> 
    @Test
    public void test_multimap() throws Exception {
        Map<String, Integer> map = ImmutableMap.of(""a"", 1, ""b"", 1, ""c"", 2);
        SetMultimap<String, Integer> multimap = Multimaps.forMap(map);
        Multimap<Integer, String> inverse = Multimaps.invertFrom(multimap, HashMultimap.<Integer, String>create());
        String json = JSON.toJSONString(inverse);
        assertEquals(""{1:[\""a\"",\""b\""],2:[\""c\""]}"", json);
    }
    </EXAMPLE_CODE> 
    <THOUGHTS> 
        - This test creates a Guava Multimap from a Map, inverts key/value relationships producing a Multimap<Integer, String>, serializes it to JSON, and asserts an exact string representation.
        - The test uses HashMultimap and the iteration order is non-deterministic, so the JSON array ordering can vary and break the strict string comparison.
        - This may lead to flakiness. Therefore, I consider it flaky. 
    </THOUGHTS> 
    <ANSWER> 
        1: the test is flaky 
    </ANSWER>
    <EXAMPLE_CODE> 
    @Test
    public void testMenuInvalidationAfterDestroy() throws Throwable {
        final A activity = getActivity();
        getInstrumentation().runOnMainSync(new Runnable() {
            @Override
            public void run() {
                activity.reset();
                assertNull(activity.getMenu());
                activity.supportInvalidateOptionsMenu();
                getInstrumentation().callActivityOnDestroy(activity);
            }
        });
        Thread.sleep(100);
        assertNull(activity.getMenu());
    }
    </EXAMPLE_CODE> 
    <THOUGHTS> 
        - This test ensures that after resetting the activity then invalidating the options menu and destroying the activity, the menu remains null.
        - The test uses a fixed Thread.sleep(100) to wait for asynchronous UI thread lifecycle completion, causing timing races and intermittent failures.
        - This may lead to flakiness. Therefore, I consider it flaky. 
    </THOUGHTS> 
    <ANSWER> 
        1: the test is flaky
    </ANSWER>  
    <EXAMPLE_CODE> 
    @Test(expected = IllegalStateException.class) 
    public void testCheckCoreVersusAndroidVersionsBad() { 
        VersionUtils.setThrownOnErrors(true); VersionUtils.checkCoreVersusAndroidVersions(""xxx""); 
    }
    </EXAMPLE_CODE>
    <THOUGHTS> 
        - This test verifies that calling checkCoreVersusAndroidVersions("xxx") with error-throwing enabled results in an IllegalStateException.
        - Its behavior is fully deterministic—given the same fixed input and configuration, the method always throws the same exception.
        - Therefore, I do not consider the test flaky. 
    </THOUGHTS> 
    <ANSWER> 
        0: the test is not flaky  
    </ANSWER>
    <EXAMPLE_CODE> 
    @Test
    public void equalsShouldBeLogicalAndNotExact() throws Exception {
        ProverTimeouts timeouts1 = new ProverTimeouts( new URI(""http://asd"") );
        ProverTimeouts timeouts2 = new ProverTimeouts( new URI(""http://asd"") );

        timeouts1.setTimeout( ""a"", Message.internal( ProposerMessage.join ) );
        timeouts1.setTimeout( ""b"", Message.internal( ProposerMessage.join ) );
        timeouts1.setTimeout( ""c"", Message.internal( ProposerMessage.join ) );

        timeouts2.setTimeout( ""b"", Message.internal( ProposerMessage.join ) );
        timeouts2.setTimeout( ""c"", Message.internal( ProposerMessage.join ) );

        timeouts1.cancelTimeout( ""a"" );

        assertEquals(timeouts1, timeouts2);
    }
    </EXAMPLE_CODE> 
    <THOUGHTS> 
        - This test verifies that two ProverTimeouts instances are considered equal based on their remaining active timeouts (logical state) rather than the exact sequence of set/cancel operations. 
        - The test uses only deterministic in-memory operations with no timing, concurrency, randomness, or external dependencies.
        - Therefore, I do not consider the test flaky.
    </THOUGHTS> 
    <ANSWER> 
        0: the test is not flaky
    </ANSWER>
        <EXAMPLE_CODE>
    @Test
    public void testCompare() throws IOException {
        OffsetRange r1 = new OffsetRange(0, 1);
        OffsetRange r2 = new OffsetRange(1, 3);
        OffsetRange r3 = new OffsetRange(1, 3);
        OffsetRange r4 = new OffsetRange(3, 4);

        assertEquals(0, OffsetRange.ReverseComparatorOnMin.compare(r2, r3));
        assertEquals(0, OffsetRange.ReverseComparatorOnMin.compare(r2, r2));
        assertTrue(OffsetRange.ReverseComparatorOnMin.compare(r2, r1) < 0);
        assertTrue(OffsetRange.ReverseComparatorOnMin.compare(r2, r4) > 0);
    }
    </EXAMPLE_CODE> 
    <THOUGHTS> 
        - The test verifies that OffsetRange.ReverseComparatorOnMin produces consistent equality and ordering results for given OffsetRange instances.
        - The test's comparator is a pure, deterministic in-memory operation with no time, I/O, or shared mutable state dependencies.
        - Therefore, I do not consider the test flaky.
    </THOUGHTS> 
    <ANSWER> 
        0: the test is not flaky 
    </ANSWER>       
{% endraw %}